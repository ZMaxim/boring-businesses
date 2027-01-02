---
name: add-region
description: Use when asked to add a new country/region row to every niche in this catalog (a full region scan), or to check whether a region is complete. Produces a complete-schema region block in every data/niches/*.yaml file plus a regenerated index, in one pull request.
---

# Add a region to the catalog

## Purpose
Add one region (ISO 3166-1 alpha-2 country code, e.g. `GB`, `AU`) to every
niche in the catalog, researched to the same evidence standard as the regions
already there. A region ships **complete or not at all**: every block the
schema carries for a region row is researched in the same change, in the
region's local currency where the field is monetary. Shipping a region with a
whole block `unknown`/absent and backfilling it later is the failure this
skill exists to prevent.

Read `skills/add-business/SKILL.md` first — its entry format, boring test,
evidence rules, allowed sources and forbidden methods all apply here. This
skill adds the region-scan procedure on top.

## The complete region row
Check `schema/niche.schema.json` for the current region shape before starting
— the schema, not this file, is the authority, and layers added since this
skill was written (for example distribution channels or entry barriers, if
present in the schema) are part of a complete row. As of writing, each
region row carries:

| block | what "researched" means |
|---|---|
| `operators` | count/text/source_url/label from a region source (register, census, association), year and definition in the text; range → `count: null`, range in text |
| `incumbent_software` | products operators in this region actually use, as written; empty only if none found |
| `incumbent_pricing` | structured entries (cap 12): product, plan, price/price_high, currency **as published for this region**, period, unit, source_url, label, `checked` date. `verified` only from the vendor's own pricing page; aggregators/comparison pages `unlabeled` at best; quote-only = price null + label `unknown` + note + checked date. Entry plan plus at most one mid plan per product; free plan = 0. Never copy or convert a price or currency from another region — a same-language neighbouring market's price is not this region's price |
| `pain_signals` | real operator complaints/workarounds with `urls` and honest `flags` (`paraphrase`, `old`, `vendor-seeded`, `customer-side`, `no-operator-complaint`, `mostly-positive`). If no operator voice exists, say so with `no-operator-complaint` rather than passing off customer or vendor text |
| `buyer` | who decides on and pays for software used by the operator: role/text/source_url/label. `verified` only for direct deciding/paying evidence naming an identifiable person/company in this niche and region, with the year in the text; use-only testimonials, vendor targeting and adjacent formats are `estimate` at best |
| `regulation` | `{level: light\|moderate\|heavy\|unknown, note}` from region evidence |
| `recurring_revenue` | `yes` / `partly` / `no` / `unknown` |
| `software_saturation` | `few` / `some` / `crowded` / `unknown` |
| `economics` | `currency` (local) + `typical_ticket`, `purchase_frequency`, `gross_margin`, `startup_capex`, `working_capital`, `owner_earnings`, `sale_multiple`, each `{text, source_url, label}`, plus `seasonality` `{level, note, source_url}`. Text states range, unit, year, definition/basis and source name; franchise/vendor/public-company/broader-category figures say so. A figure published only in a foreign currency does not fill a local-currency field |
| `customer_acquisition` | `discovery_channels`, `contract_length`, `churn`, `payment_terms`, `collection_risk`, each `{text, source_url, label}`. Churn needs period and basis; retention/tenure proxies keep their basis and are never converted into churn rates. "No contract / per-job" is a sourced answer, not `unknown` |

Individual fields may stay `unknown` only where no defensible source exists
for that niche after a real search. `unknown` means: text starts with
"unknown", `source_url: null`, label `unknown`, and no numeric proxy or
unnamed-source claim hiding in the text. A whole block left `unknown` across
the region means the scan is not done — do not open the pull request.

## Evidence rules (region scan specifics)
- **Never copy across regions.** No count, figure, price, currency, software
  list, pain signal, buyer or acquisition evidence moves from another
  region's row into the new one. Same language ≠ same market.
- **One source per field.** Each field's text may claim only what its cited
  page supports. A claim split across two sources keeps only the part its
  cited page proves, unless the schema gives the field a list of URLs.
- **Labels are earned by the opened page.** `verified` = primary/direct
  evidence for that exact field, checked on the cited page. A search-result
  snippet never earns `verified` — open the page. `estimate` = the source
  itself presents an estimate/range/planning figure, or weaker indirect
  evidence (buyer). `unlabeled` = sourced, certainty unestablished,
  secondary/aggregator grade.
- **Metric must match the field.** A site-visit fee is not a typical ticket,
  a revenue share is not gross margin, a hardware or per-transaction fee is
  not software pricing, a platform's user count is not an operator count.
  Name proxies as proxies or leave the field `unknown`.
- **Clean URLs.** No spaces (percent-encode), no tracking parameters, prefer
  `https://` where the same page serves securely.
- Neutral entries only: no suitability scores, rankings or personal
  judgments anywhere in the row.

## Procedure
1. **Scope.** Confirm the region code, local currency, and the niche list
   (`data/niches/*.yaml` — every file gets the new region row; single-row
   regions like `GB`/`IL`/`North America` in a few files do not count as the
   region existing). Check `ROADMAP.md` for the queued order and any layers
   the region must ship with.
2. **Research niche by niche, block by block.** For each niche, gather the
   complete row above from free public pages read by hand (official
   statistics and trade associations for counts; vendor pricing pages for
   pricing; operator forums/reviews for pain). Stage results in batch files
   as you go so a rate limit or interruption loses nothing; mark rows a
   limit left unsearched as unsearched, never as `unknown`.
3. **Write rows without touching other regions.** Insert the new region
   block into each YAML file; every other region and top-level field stays
   byte-identical. Verify this with a diff-scope check (parsed comparison
   outside the new block) before pushing — a staged file holding only the
   new region can silently delete the rest.
4. **Regenerate and validate.** `python3 scripts/build_index.py`, then
   `python3 scripts/validate.py` and `python3 scripts/build_index.py
   --check`. The index is generated, never hand-edited.
5. **Critical audit before opening the PR.** Structural checks passing is
   not a critical review. Re-open cited sources for the risk-bearing fields
   (every `verified` field and every monetary figure) and check exact
   figure, unit, scope, attribution and label against the page. Demote or
   drop whatever the page does not support, scan the whole batch for the
   same defect class, and recompute every count in the PR title/body from
   the final audited data (filled/total per block, label split). Thin
   blocks (churn, owner earnings, gross margin) are reported as evidence
   ceilings, not padded.
6. **One pull request.** The whole region lands in one PR, with `ROADMAP.md`
   updated in the same PR (region marked done, next item named). Do not
   stack PRs or open a second PR while this one is open; research for later
   tasks may be staged as files meanwhile. After pushing review fixes,
   comment on the PR stating what was fixed, in which commit, what was kept
   deliberately and why, and that it awaits re-review. Merge only after
   review comments are checked and a review received, or on the maintainer's
   explicit instruction for that PR.

## Forbidden
Everything in `skills/add-business/SKILL.md` (sign-ups, paid credits, bulk
scraping, contacting people, evading site terms), plus:
- No personal data in catalog rows: no operator contact lists, emails, phone
  numbers or named individuals beyond what a cited public source states for
  buyer evidence.
- No credentials, API keys or tokens in files, commits or PR text.
- Do not push to `main`; contribute through a pull request.

## Final checklist
- [ ] Every niche file has the new region row; no other region changed
      (diff-scope verified).
- [ ] Every schema block researched; no block all-`unknown`/absent;
      remaining `unknown`s are per-field evidence ceilings.
- [ ] Local currency throughout; no figure, price or currency copied or
      converted from another region.
- [ ] Every `verified` label earned on the opened cited page; snippets
      never promoted; one source per field.
- [ ] `unknown` fields: text starts "unknown", `source_url: null`, no
      hidden numbers.
- [ ] Index regenerated; validator and index check pass.
- [ ] PR counts recomputed from final audited data; ROADMAP updated in the
      same PR.
