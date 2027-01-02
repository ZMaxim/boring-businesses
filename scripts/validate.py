#!/usr/bin/env python3
"""Validate data/niches/*.yaml against schema/niche.schema.json plus repo rules.

Checks: required fields, no unknown fields, allowed values, slug equals file name,
unique slugs, names and aliases, a source link for every number, pain links are URLs,
boring verdict consistent with the five checks, region keys, and no suitability-rating fields.
Needs PyYAML and jsonschema.
"""
import datetime
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
NICHES = ROOT / "data" / "niches"
SCHEMA = ROOT / "schema" / "niche.schema.json"

TOP = ["slug", "name", "aliases", "sector", "skills", "boring", "regions"]
TOP_OPTIONAL = ["incumbent_software", "pain_signals", "subreddits"]
REGION = ["operators", "incumbent_software", "pain_signals", "buyer", "regulation",
          "recurring_revenue", "software_saturation", "economics", "customer_acquisition"]
ACQ_FIELDS = ["discovery_channels", "contract_length", "churn", "payment_terms",
              "collection_risk"]
ECON_METRICS = ["typical_ticket", "purchase_frequency", "gross_margin", "startup_capex",
                "working_capital", "owner_earnings", "sale_multiple"]
REGION_OPTIONAL = ["note", "incumbent_pricing"]
PRICING_PERIODS = ["month", "year", "one-time", "per-job", "unknown"]
PRICING_REQUIRED = ["product", "plan", "price", "price_high", "currency", "period",
                    "unit", "source_url", "label", "checked"]
PRICING_OPTIONAL = ["billing_note", "note"]
SECTORS = ["Property & storage", "Auto & transport", "Personal care & beauty",
           "Natural, health products & wellness", "Home & trade services", "Food & hospitality",
           "Health & clinic back office", "Education & childcare", "Agriculture",
           "Waste & environmental", "Professional services", "Events", "Pets",
           "Light manufacturing & print", "Payments & cash services", "Energy & oilfield services"]
SKILLS = ["scheduling", "routing", "dispatch", "compliance records", "payments & billing",
          "accounting sync", "integrations", "mobile field app", "inventory", "estimates & quotes",
          "CRM", "POS", "reporting", "documents & paperwork", "AI / voice agent", "hardware & devices"]
PAIN_FLAGS = ["paraphrase", "old", "vendor-seeded", "customer-side", "no-operator-complaint", "mostly-positive"]
CHECKS = ["unglamorous", "needed_not_wanted", "steady_demand",
          "physical_local_recurring_or_compliance", "run_by_operators"]
RESULTS = ["pass", "mild", "fail", "unrecorded"]
VERDICTS = ["Boring", "Borderline", "Not boring"]
LABELS = ["verified", "estimate", "unlabeled", "unknown"]
BUYER_ROLES = ["owner-operator", "business-owner", "manager", "franchise-hq",
               "institution", "association-board", "unknown"]
UNNAMED_SOURCE = re.compile(
    r"\b(another|other|some) (guide|guides|summary|summaries|source|sources|study|studies)\b|\belsewhere\b",
    re.IGNORECASE)
FIGURE = re.compile(
    r"[$€£₪]\s?\d|\d+(?:\.\d+)?\s?%|\b\d+(?:\.\d+)?x\b|\b\d{1,3}(?:,\d{3})+\b|\b\d+\s?[-–]\s?\d+\b")
FIGURE_ALLOWLIST = re.compile(r"\bItem (?:7|19)\b|\b3PL\b|\bB2B\b", re.IGNORECASE)
BANNED_KEYS = {"fit", "fit_reason", "score", "rating", "rank", "priority", "suitability"}
SLUG = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
URL = re.compile(r"^https?://\S+$")
ISO_REGIONS = {
    "AD", "AE", "AF", "AG", "AI", "AL", "AM", "AO", "AQ", "AR", "AS", "AT", "AU", "AW", "AX", "AZ",
    "BA", "BB", "BD", "BE", "BF", "BG", "BH", "BI", "BJ", "BL", "BM", "BN", "BO", "BQ", "BR", "BS",
    "BT", "BV", "BW", "BY", "BZ", "CA", "CC", "CD", "CF", "CG", "CH", "CI", "CK", "CL", "CM", "CN",
    "CO", "CR", "CU", "CV", "CW", "CX", "CY", "CZ", "DE", "DJ", "DK", "DM", "DO", "DZ", "EC", "EE",
    "EG", "EH", "ER", "ES", "ET", "FI", "FJ", "FK", "FM", "FO", "FR", "GA", "GB", "GD", "GE", "GF",
    "GG", "GH", "GI", "GL", "GM", "GN", "GP", "GQ", "GR", "GS", "GT", "GU", "GW", "GY", "HK", "HM",
    "HN", "HR", "HT", "HU", "ID", "IE", "IL", "IM", "IN", "IO", "IQ", "IR", "IS", "IT", "JE", "JM",
    "JO", "JP", "KE", "KG", "KH", "KI", "KM", "KN", "KP", "KR", "KW", "KY", "KZ", "LA", "LB", "LC",
    "LI", "LK", "LR", "LS", "LT", "LU", "LV", "LY", "MA", "MC", "MD", "ME", "MF", "MG", "MH", "MK",
    "ML", "MM", "MN", "MO", "MP", "MQ", "MR", "MS", "MT", "MU", "MV", "MW", "MX", "MY", "MZ", "NA",
    "NC", "NE", "NF", "NG", "NI", "NL", "NO", "NP", "NR", "NU", "NZ", "OM", "PA", "PE", "PF", "PG",
    "PH", "PK", "PL", "PM", "PN", "PR", "PS", "PT", "PW", "PY", "QA", "RE", "RO", "RS", "RU", "RW",
    "SA", "SB", "SC", "SD", "SE", "SG", "SH", "SI", "SJ", "SK", "SL", "SM", "SN", "SO", "SR", "SS",
    "ST", "SV", "SX", "SY", "SZ", "TC", "TD", "TF", "TG", "TH", "TJ", "TK", "TL", "TM", "TN", "TO",
    "TR", "TT", "TV", "TW", "TZ", "UA", "UG", "UM", "US", "UY", "UZ", "VA", "VC", "VE", "VG", "VI",
    "VN", "VU", "WF", "WS", "YE", "YT", "ZA", "ZM", "ZW",
}
NAMED_REGIONS = {"North America"}

errors = []


def err(path, msg):
    errors.append(f"{path.relative_to(ROOT)}: {msg}")


def keys(path, obj, required, where, optional=()):
    if not isinstance(obj, dict):
        err(path, f"{where} must be a mapping")
        return False
    allowed = set(required) | set(optional)
    for k in required:
        if k not in obj:
            err(path, f"{where} missing '{k}'")
    for k in obj:
        if k not in allowed:
            err(path, f"{where} unknown field '{k}'")
    return True


def one_of(path, value, allowed, where):
    if value not in allowed:
        err(path, f"{where} is {value!r}, allowed: {', '.join(allowed)}")


def text(path, value, where, allow_empty=False):
    if not isinstance(value, str) or (not allow_empty and not value.strip()):
        err(path, f"{where} must be {'a string' if allow_empty else 'a non-empty string'}")
        return False
    return True


def url_or_none(path, value, where):
    if value is not None and not (isinstance(value, str) and URL.match(value)):
        err(path, f"{where} must be an http(s) link or null")


def url_list(path, value, where):
    if not isinstance(value, list) or not all(isinstance(v, str) for v in value):
        err(path, f"{where} must be a list of http(s) links")
        return
    if len(set(value)) != len(value):
        err(path, f"{where} has duplicates")
    for i, v in enumerate(value):
        if not URL.match(v):
            err(path, f"{where}[{i}] must be an http(s) link")


def str_list(path, value, where, allowed=None):
    if not isinstance(value, list) or not all(isinstance(v, str) for v in value):
        err(path, f"{where} must be a list of strings")
        return []
    if len(set(value)) != len(value):
        err(path, f"{where} has duplicates")
    if allowed is not None:
        for v in value:
            one_of(path, v, allowed, f"{where} item")
    return value


def banned(path, obj, where=""):
    if isinstance(obj, dict):
        for k, v in obj.items():
            if str(k).lower() in BANNED_KEYS:
                err(path, f"suitability field '{where}{k}' is not allowed; keep entries neutral")
            banned(path, v, f"{where}{k}.")
    elif isinstance(obj, list):
        for v in obj:
            banned(path, v, where)


def check_boring(path, b):
    if not keys(path, b, ["checks", "verdict", "reason"], "boring"):
        return
    text(path, b.get("reason"), "boring.reason")
    verdict = b.get("verdict")
    one_of(path, verdict, VERDICTS, "boring.verdict")
    checks = b.get("checks")
    if not keys(path, checks, CHECKS, "boring.checks"):
        return
    results = []
    for c in CHECKS:
        item = checks.get(c)
        if keys(path, item, ["result", "reason"], f"boring.checks.{c}"):
            one_of(path, item.get("result"), RESULTS, f"boring.checks.{c}.result")
            text(path, item.get("reason"), f"boring.checks.{c}.reason", allow_empty=True)
            results.append(item.get("result"))
    if len(results) != 5:
        return
    possible = possible_verdicts(results)
    if verdict in VERDICTS and verdict not in possible:
        err(path, f"boring.verdict is {verdict} but the recorded checks allow {', '.join(sorted(possible))}")


def verdict_from_counts(fails, milds):
    if fails >= 2:
        return "Not boring"
    if fails == 1 or milds >= 2:
        return "Borderline"
    return "Boring"


def possible_verdicts(results):
    """Verdicts still possible if each unrecorded check is later pass, mild or fail."""
    from itertools import product
    recorded = [r for r in results if r != "unrecorded"]
    missing = results.count("unrecorded")
    if missing == 0:
        return {verdict_from_counts(recorded.count("fail"), recorded.count("mild"))}
    possible = set()
    base_fails, base_milds = recorded.count("fail"), recorded.count("mild")
    for fill in product(["pass", "mild", "fail"], repeat=missing):
        possible.add(verdict_from_counts(base_fails + fill.count("fail"), base_milds + fill.count("mild")))
    return possible


def check_operators(path, ops, where):
    if not keys(path, ops, ["count", "text", "source_url", "label"], where):
        return
    count = ops.get("count")
    if count is not None and (not isinstance(count, int) or isinstance(count, bool) or count < 0):
        err(path, f"{where}.count must be a non-negative integer or null")
    text(path, ops.get("text"), f"{where}.text")
    url_or_none(path, ops.get("source_url"), f"{where}.source_url")
    one_of(path, ops.get("label"), LABELS, f"{where}.label")
    has_number = count is not None or (isinstance(ops.get("text"), str) and re.search(r"\d", ops["text"]))
    if has_number and not ops.get("source_url"):
        err(path, f"{where} has a number but no source_url")
    if ops.get("label") == "unknown" and count is not None:
        err(path, f"{where}.label is unknown but {where}.count is set")
    if ops.get("label") != "unknown" and count is None and not has_number:
        err(path, f"{where} has no number; label should be unknown")


def check_pains(path, pains, where):
    if not isinstance(pains, list):
        err(path, f"{where} must be a list")
        return
    for i, p in enumerate(pains):
        pw = f"{where}[{i}]"
        if keys(path, p, ["text", "urls", "flags"], pw):
            text(path, p.get("text"), f"{pw}.text")
            url_list(path, p.get("urls"), f"{pw}.urls")
            str_list(path, p.get("flags"), f"{pw}.flags", PAIN_FLAGS)


SUBREDDIT = re.compile(r"^r/[A-Za-z0-9_]{2,21}$")


def check_subreddits(path, subs):
    if not isinstance(subs, list):
        err(path, "subreddits must be a list")
        return
    seen = set()
    for i, s in enumerate(subs):
        sw = f"subreddits[{i}]"
        if keys(path, s, ["name", "url", "audience", "note"], sw):
            name = s.get("name")
            if not (isinstance(name, str) and SUBREDDIT.match(name)):
                err(path, f"{sw}.name {name!r} must look like r/Example")
            elif name.lower() in seen:
                err(path, f"{sw}.name {name} is duplicated")
            else:
                seen.add(name.lower())
                expected = f"https://www.reddit.com/{name}/"
                if s.get("url") != expected:
                    err(path, f"{sw}.url must be {expected}")
            one_of(path, s.get("audience"), ["operators", "mixed", "customers", "unknown"], f"{sw}.audience")
            text(path, s.get("note"), f"{sw}.note", allow_empty=True)


def check_economics(path, econ, where):
    if not keys(path, econ, ["currency"] + ECON_METRICS + ["seasonality"], where):
        return
    currency = econ.get("currency")
    if not (isinstance(currency, str) and re.match(r"^[A-Z]{3}$", currency)):
        err(path, f"{where}.currency must be a 3-letter ISO currency code")
    for m in ECON_METRICS:
        mw = f"{where}.{m}"
        item = econ.get(m)
        if not keys(path, item, ["text", "source_url", "label"], mw):
            continue
        text(path, item.get("text"), f"{mw}.text")
        url_or_none(path, item.get("source_url"), f"{mw}.source_url")
        one_of(path, item.get("label"), LABELS, f"{mw}.label")
        if item.get("label") == "unknown":
            if item.get("source_url"):
                err(path, f"{mw}.label is unknown but source_url is set")
            if isinstance(item.get("text"), str) and not item["text"].startswith("unknown"):
                err(path, f"{mw}.label is unknown but text does not start with 'unknown'")
        elif item.get("label") in LABELS and not item.get("source_url"):
            err(path, f"{mw} has a figure but no source_url")
        if isinstance(item.get("text"), str) and item["text"].startswith("unknown") and item.get("label") != "unknown":
            err(path, f"{mw}.text starts with 'unknown' but label is not unknown (source_url must be null)")
    season = econ.get("seasonality")
    sw = f"{where}.seasonality"
    if keys(path, season, ["level", "note", "source_url"], sw):
        one_of(path, season.get("level"), ["none", "moderate", "strong", "unknown"], f"{sw}.level")
        text(path, season.get("note"), f"{sw}.note")
        url_or_none(path, season.get("source_url"), f"{sw}.source_url")
        if season.get("level") == "unknown" and season.get("source_url"):
            err(path, f"{sw}.level is unknown but source_url is set")
        if season.get("level") in ("none", "moderate", "strong") and not season.get("source_url"):
            err(path, f"{sw} has a level but no source_url")


def check_customer_acquisition(path, acq, where):
    if not keys(path, acq, ACQ_FIELDS, where):
        return
    for m in ACQ_FIELDS:
        mw = f"{where}.{m}"
        item = acq.get(m)
        if not keys(path, item, ["text", "source_url", "label"], mw):
            continue
        text(path, item.get("text"), f"{mw}.text")
        url_or_none(path, item.get("source_url"), f"{mw}.source_url")
        one_of(path, item.get("label"), LABELS, f"{mw}.label")
        if item.get("label") == "unknown":
            if item.get("source_url"):
                err(path, f"{mw}.label is unknown but source_url is set")
            if isinstance(item.get("text"), str) and not item["text"].startswith("unknown"):
                err(path, f"{mw}.label is unknown but text does not start with 'unknown'")
        elif item.get("label") in LABELS and not item.get("source_url"):
            err(path, f"{mw} has a claim but no source_url")
        if isinstance(item.get("text"), str) and item["text"].startswith("unknown") and item.get("label") != "unknown":
            err(path, f"{mw}.text starts with 'unknown' but label is not unknown (source_url must be null)")


def check_buyer(path, buyer, where):
    if not keys(path, buyer, ["role", "text", "source_url", "label"], where):
        return
    one_of(path, buyer.get("role"), BUYER_ROLES, f"{where}.role")
    text(path, buyer.get("text"), f"{where}.text")
    url_or_none(path, buyer.get("source_url"), f"{where}.source_url")
    one_of(path, buyer.get("label"), LABELS, f"{where}.label")
    body = buyer.get("text") if isinstance(buyer.get("text"), str) else ""
    if UNNAMED_SOURCE.search(body):
        err(path, f"{where}.text cites an unnamed source; drop the claim or link the source in this file")
    if buyer.get("label") == "unknown":
        if buyer.get("role") != "unknown":
            err(path, f"{where}.label is unknown but role is not unknown")
        if buyer.get("source_url"):
            err(path, f"{where}.label is unknown but source_url is set")
        if body and not body.startswith("unknown"):
            err(path, f"{where}.label is unknown but text does not start with 'unknown'")
        if FIGURE.search(FIGURE_ALLOWLIST.sub("", body)):
            err(path, f"{where}.text embeds a figure in an unknown field with no source_url")
    elif buyer.get("label") in LABELS:
        if not buyer.get("source_url"):
            err(path, f"{where} has a buyer claim but no source_url")
        if buyer.get("role") == "unknown":
            err(path, f"{where}.label is not unknown but role is unknown")
        if body.startswith("unknown"):
            err(path, f"{where}.text starts with 'unknown' but label is not unknown (source_url must be null)")


def check_pricing(path, pricing, where):
    if not isinstance(pricing, list):
        err(path, f"{where} must be a list")
        return
    if len(pricing) > 12:
        err(path, f"{where} has {len(pricing)} entries; cap is 12 (entry + one mid plan per product, breadth over depth)")
    seen = set()
    for i, e in enumerate(pricing):
        ew = f"{where}[{i}]"
        if not keys(path, e, PRICING_REQUIRED, ew, PRICING_OPTIONAL):
            continue
        text(path, e.get("product"), f"{ew}.product")
        for f in ("plan", "unit"):
            if e.get(f) is not None:
                text(path, e.get(f), f"{ew}.{f}")
        for f in PRICING_OPTIONAL:
            if f in e:
                text(path, e.get(f), f"{ew}.{f}")
        one_of(path, e.get("period"), PRICING_PERIODS, f"{ew}.period")
        one_of(path, e.get("label"), LABELS, f"{ew}.label")
        url_or_none(path, e.get("source_url"), f"{ew}.source_url")
        price, high = e.get("price"), e.get("price_high")
        for f, v in (("price", price), ("price_high", high)):
            if v is not None and (isinstance(v, bool) or not isinstance(v, (int, float)) or v < 0):
                err(path, f"{ew}.{f} must be a non-negative number or null")
        if isinstance(price, (int, float)) and isinstance(high, (int, float)) and high < price:
            err(path, f"{ew}.price_high is below price")
        if high is not None and price is None:
            err(path, f"{ew}.price_high is set but price is null")
        cur = e.get("currency")
        if cur is not None and not (isinstance(cur, str) and re.fullmatch(r"[A-Z]{3}", cur)):
            err(path, f"{ew}.currency must be an ISO 4217 code or null")
        checked = e.get("checked")
        try:
            day = datetime.date.fromisoformat(checked) if isinstance(checked, str) else None
        except ValueError:
            day = None
        if day is None:
            err(path, f"{ew}.checked must be a YYYY-MM-DD date")
        elif day > (datetime.datetime.now(datetime.timezone.utc)
                    + datetime.timedelta(hours=14)).date():
            # UTC+14 is the furthest-ahead timezone, so this is the latest
            # calendar date anywhere; a local date must not fail UTC CI.
            err(path, f"{ew}.checked is in the future")
        if e.get("label") == "unknown":
            if price is not None:
                err(path, f"{ew}.label is unknown but price is set")
            if not str(e.get("note") or "").strip():
                err(path, f"{ew}.label is unknown but note does not say quote-based / not published")
        elif e.get("label") in LABELS:
            if price is None:
                err(path, f"{ew}.label is not unknown but price is null")
            if not e.get("source_url"):
                err(path, f"{ew} has a price but no source_url")
            if not cur:
                err(path, f"{ew} has a price but no currency")
            if e.get("period") == "unknown":
                err(path, f"{ew} has a price but period is unknown")
        key = (str(e.get("product") or "").strip().lower(), str(e.get("plan") or "").strip().lower())
        if key in seen:
            err(path, f"{ew} duplicates product/plan {key}")
        seen.add(key)


def check_region(path, region, block):
    where = f"regions.{region}"
    if not keys(path, block, REGION, where, REGION_OPTIONAL):
        return
    check_operators(path, block.get("operators"), f"{where}.operators")
    text(path, block.get("incumbent_software"), f"{where}.incumbent_software", allow_empty=True)
    check_pains(path, block.get("pain_signals"), f"{where}.pain_signals")
    if "note" in block:
        text(path, block.get("note"), f"{where}.note", allow_empty=True)
    if "incumbent_pricing" in block:
        check_pricing(path, block.get("incumbent_pricing"), f"{where}.incumbent_pricing")
    check_buyer(path, block.get("buyer"), f"{where}.buyer")
    reg = block.get("regulation")
    if keys(path, reg, ["level", "note"], f"{where}.regulation"):
        one_of(path, reg.get("level"), ["light", "moderate", "heavy", "unknown"], f"{where}.regulation.level")
        text(path, reg.get("note"), f"{where}.regulation.note", allow_empty=True)
    one_of(path, block.get("recurring_revenue"), ["yes", "partly", "no", "unknown"], f"{where}.recurring_revenue")
    one_of(path, block.get("software_saturation"), ["few", "some", "crowded", "unknown"], f"{where}.software_saturation")
    if block.get("software_saturation") not in (None, "unknown") and not str(block.get("incumbent_software") or "").strip():
        err(path, f"{where}.software_saturation is set but incumbent_software is empty")
    check_economics(path, block.get("economics"), f"{where}.economics")
    check_customer_acquisition(path, block.get("customer_acquisition"),
                               f"{where}.customer_acquisition")


def validate(path, seen):
    try:
        d = yaml.safe_load(path.read_text(encoding="utf-8"))
    except yaml.YAMLError as e:
        err(path, f"invalid YAML: {e}")
        return
    if not keys(path, d, TOP, "top level", TOP_OPTIONAL):
        return
    banned(path, d)
    if "incumbent_software" in d:
        text(path, d.get("incumbent_software"), "incumbent_software", allow_empty=True)
    if "pain_signals" in d:
        check_pains(path, d.get("pain_signals"), "pain_signals")
    if "subreddits" in d:
        check_subreddits(path, d.get("subreddits"))

    slug = d.get("slug")
    if not (isinstance(slug, str) and SLUG.match(slug)):
        err(path, f"slug {slug!r} must be lowercase words joined by hyphens")
    elif slug != path.stem:
        err(path, f"slug '{slug}' does not match file name '{path.stem}'")

    name = d.get("name")
    text(path, name, "name")
    aliases = str_list(path, d.get("aliases"), "aliases")
    for label, value in [("slug", slug), ("name", name)] + [("alias", a) for a in aliases]:
        if not isinstance(value, str):
            continue
        key = value.strip().lower()
        if key in seen and seen[key][0] != path:
            err(path, f"{label} '{value}' duplicates {seen[key][1]} in {seen[key][0].name}")
        elif key in seen and label != "slug" and seen[key][1] != "slug":
            err(path, f"{label} '{value}' repeats {seen[key][1]} in the same file")
        else:
            seen[key] = (path, label)

    one_of(path, d.get("sector"), SECTORS, "sector")
    str_list(path, d.get("skills"), "skills", SKILLS)
    check_boring(path, d.get("boring"))

    regions = d.get("regions")
    if not isinstance(regions, dict) or not regions:
        err(path, "regions must be a non-empty mapping")
        return d
    for region, block in regions.items():
        if not (isinstance(region, str) and (region in ISO_REGIONS or region in NAMED_REGIONS)):
            err(path, f"region key {region!r} must be an ISO 3166-1 alpha-2 country code or an allowed named region")
            continue
        check_region(path, region, block)
    return d


def jsonschema_pass(docs):
    try:
        import json
        import jsonschema
    except ImportError:
        errors.append("jsonschema is required: pip install -r requirements.txt")
        return
    schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
    v = jsonschema.Draft202012Validator(schema)
    for path, d in docs:
        for e in v.iter_errors(d):
            err(path, "schema: " + e.message)


def main():
    files = sorted(NICHES.glob("*.yaml"))
    if not files:
        print("no niche files in data/niches")
        return 1
    stray = [p.name for p in NICHES.iterdir() if p.suffix != ".yaml"]
    if stray:
        errors.append("data/niches: non-YAML files: " + ", ".join(sorted(stray)))
    seen, docs = {}, []
    for path in files:
        d = validate(path, seen)
        if d is not None:
            docs.append((path, d))
    jsonschema_pass(docs)
    if errors:
        print("\n".join(errors))
        print(f"{len(errors)} error(s) in {len(files)} niche files")
        return 1
    print(f"ok: {len(files)} niche files valid")
    return 0


if __name__ == "__main__":
    sys.exit(main())
