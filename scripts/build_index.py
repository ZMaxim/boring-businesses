#!/usr/bin/env python3
"""Regenerate data/index.csv and data/index.json from data/niches/*.yaml.

One row per niche-region, so a reader can filter by country or named region.

Usage: python3 scripts/build_index.py          rewrite the index files
       python3 scripts/build_index.py --check  exit 1 if they are out of date
"""
import csv
import io
import json
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
NICHES = ROOT / "data" / "niches"
CHECKS = ["unglamorous", "needed_not_wanted", "steady_demand",
          "physical_local_recurring_or_compliance", "run_by_operators"]
ECON_METRICS = ["typical_ticket", "purchase_frequency", "gross_margin", "startup_capex",
                "working_capital", "owner_earnings", "sale_multiple"]
ACQ_FIELDS = ["discovery_channels", "contract_length", "churn", "payment_terms",
              "collection_risk"]
COLUMNS = ["slug", "name", "aliases", "sector", "region", "operator_count",
           "operator_label", "skills", "buyer", "buyer_label", "regulation", "recurring_revenue",
           "software_saturation", "economics_filled", "seasonality",
           "customer_acquisition_filled", "pricing_filled",
           "pricing_unknown", "price_min_monthly", "pricing_currency",
           "boring_verdict", "subreddits"] + [f"check_{c}" for c in CHECKS] + ["file"]


def load_niches():
    docs = []
    for path in sorted(NICHES.glob("*.yaml")):
        docs.append(yaml.safe_load(path.read_text(encoding="utf-8")))
    return sorted(docs, key=lambda d: d["slug"])


def flatten(d, region, block):
    ops = block["operators"]
    pricing = block.get("incumbent_pricing") or []
    priced = [e for e in pricing if e.get("price") is not None]
    monthly = [e for e in priced if e.get("period") == "month" and e["price"] > 0]  # lowest paid; free plans excluded
    currencies = {e.get("currency") for e in monthly}
    # Native currency only, never converted; a minimum across currencies
    # would be meaningless, so it stays empty when they mix.
    price_min = min((e["price"] for e in monthly), default="") if len(currencies) == 1 else ""
    price_cur = next(iter(currencies)) if len(currencies) == 1 else ""
    row = {
        "slug": d["slug"],
        "name": d["name"],
        "aliases": "; ".join(d["aliases"]),
        "sector": d["sector"],
        "region": region,
        "operator_count": "" if ops["count"] is None else ops["count"],
        "operator_label": ops["label"],
        "skills": "; ".join(d["skills"]),
        "buyer": block["buyer"]["role"],
        "buyer_label": block["buyer"]["label"],
        "regulation": block["regulation"]["level"],
        "recurring_revenue": block["recurring_revenue"],
        "software_saturation": block["software_saturation"],
        # Count of the 8 economics fields with evidence (7 metrics + seasonality).
        # Coverage only: the figures themselves are not comparable across entries.
        "economics_filled": sum(1 for m in ECON_METRICS
                                if block["economics"][m]["label"] != "unknown")
                            + (1 if block["economics"]["seasonality"]["level"] != "unknown" else 0),
        "seasonality": block["economics"]["seasonality"]["level"],
        # Coverage only (0-5 fields with evidence), like economics_filled.
        "customer_acquisition_filled": sum(
            1 for m in ACQ_FIELDS
            if block["customer_acquisition"][m]["label"] != "unknown"),
        # Priced entries / quote-only unknown entries. Both 0 = not researched.
        "pricing_filled": len(priced),
        "pricing_unknown": sum(1 for e in pricing if e.get("label") == "unknown"),
        "price_min_monthly": price_min,
        "pricing_currency": price_cur,
        "boring_verdict": d["boring"]["verdict"],
        "subreddits": "; ".join(s["name"] for s in d.get("subreddits", [])),
        "file": f"data/niches/{d['slug']}.yaml",
    }
    for c in CHECKS:
        row[f"check_{c}"] = d["boring"]["checks"][c]["result"]
    return row


def render(docs):
    rows = []
    for d in docs:
        for region in sorted(d["regions"]):
            rows.append(flatten(d, region, d["regions"][region]))
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=COLUMNS, lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
    return buf.getvalue(), json.dumps(rows, indent=2, ensure_ascii=False) + "\n"


def main():
    csv_text, json_text = render(load_niches())
    targets = {ROOT / "data" / "index.csv": csv_text, ROOT / "data" / "index.json": json_text}
    if "--check" in sys.argv:
        stale = [p.name for p, text in targets.items()
                 if not p.exists() or p.read_text(encoding="utf-8") != text]
        if stale:
            print("out of date: " + ", ".join(stale) + ". Run: python3 scripts/build_index.py")
            return 1
        print("index up to date")
        return 0
    for p, text in targets.items():
        p.write_text(text, encoding="utf-8")
    print(f"wrote data/index.csv and data/index.json ({csv_text.count(chr(10)) - 1} niche-region rows)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
