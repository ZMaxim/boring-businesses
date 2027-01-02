# Contributing

Contributions are welcome: new niches, better sources, corrections, extra regions, and filling in fields marked `unknown`.

## How to contribute
1. Fork the repo and create a branch.
2. Make your change in `data/niches/`. One file per niche, named `<slug>.yaml`.
3. Install the tools: `pip install -r requirements.txt`.
4. Regenerate the index: `python3 scripts/build_index.py`.
5. Check: `python3 scripts/validate.py` and `python3 scripts/build_index.py --check`.
6. Open a pull request and fill in the template.

To add a niche, follow `skills/add-business/SKILL.md`; to add a region, follow `skills/add-region/SKILL.md` (complete-schema, one pull request). Agents can use them directly. Reader-facing skills (`profile-interview`, `market-entry`) live alongside them in `skills/<skill-name>/SKILL.md`; their privacy gating is in `SECURITY.md` — profiles stay with the user and no personal data goes into catalog rows.

## Regions
Put facts that vary by country under `regions`. Use an ISO 3166-1 alpha-2 code (`US`, `CA`, `BR`, `GB`, `DE`, `IL`) or a named region (`North America`) when the source itself covers that named area. Keep facts that are true of the niche everywhere at the top level. Do not copy a count, software list, pain signal, economics figure or customer-acquisition evidence from one region into another.

**Adding a region means researching the whole region row** (`skills/add-region/SKILL.md`). A new region ships complete in one pull request: every block the schema carries — operators, incumbent software and pricing, pain signals, buyer, regulation, recurring revenue, software saturation, per-niche `economics` (in the region's currency), `customer_acquisition`, plus any layer added since (distribution channels, entry barriers) — researched with the same evidence rules as every other field. Do not ship a region with a whole block `unknown`/absent; individual fields may stay `unknown` only where no defensible source exists for that niche. Never copy figures, prices or currencies from another region.

## Evidence rules
- Every number needs a source link in the same file.
- Quotes are verbatim and linked. If the text is not a verbatim quote, add the `paraphrase` flag. Also mark threads older than about two years, vendor-seeded or vendor-authored threads, and customer-side complaints in `flags`.
- A pain signal may cite several pages; put every link in `urls`.
- Label a count `verified` only when it was checked on the cited source and is not a modeled or secondary figure. A source page using the word "verified" is not enough. Label a count `estimate` only when the source text itself says estimate. Use `unlabeled` when there is a sourced figure but certainty was not established. Use `unknown` when there is no credible figure.
- If software or pain evidence was not recorded for a specific region, keep it at the top level and say so in the region `note`. Do not copy it into each region.
- Economics figures follow the same rule as counts: every figure needs a source link in the same file, and the text must state the range, unit, year, definition/basis and source name. Label a guide/range/planning figure `estimate`, a sourced figure of unestablished certainty `unlabeled`, and use `unknown` (text starting with "unknown", `source_url: null`) when no defensible figure exists. Say in the text when a figure is franchise-based, vendor-published, from a public company, or from a broader category than the niche. Do not average or combine sources into a synthetic figure. Seasonality needs a source too, unless its level is `unknown`.
- Customer-acquisition fields follow the same rule: sourced text with basis and source named, `estimate`/`unlabeled`/`unknown` labels, unknown means `source_url: null`. Record churn only with period and basis; do not convert retention/tenure proxies into churn rates. "No contract / per-job" needs a source like any other claim.
- Subreddits must exist and be verified before listing; label `audience` honestly (operators, mixed, customers, unknown), note who actually posts there, and record no subscriber counts.
- Do not invent numbers, software names, quotes or links. Use `unknown`, `null` or an empty value.
- Use free public sources, read by hand. No bulk scraping, sign-ups, paid sources or contacting people.

## Neutral entries
Entries describe the niche, not whether it suits anyone in particular. Do not add suitability scores, rankings or personal judgments. Fill `skills`, and each region's `buyer`, `regulation`, `recurring_revenue`, `software_saturation`, `economics` and `customer_acquisition`, only from evidence. `buyer` is who decides on and pays for software used by the operator (role, text, source link, label); a non-unknown buyer needs a source link in the same file, and an unknown buyer carries no figures or unnamed-source claims. `incumbent_pricing` is a list of structured entries (product, plan, price/price_high, currency as published, period, unit, source_url, label, checked date). `verified` only from the vendor's own pricing page; aggregators and vendor comparison pages are `unlabeled` at best. Quote-only / not published is price null, label `unknown`, with a note and checked date — absent or empty means not researched yet. Never copy or convert a price across regions or currencies. Entry plan plus at most one mid plan per product; free plans are price 0.

## Boring or not
Record all five boring checks. Borderline and Not boring niches may be listed too, with the checks they fail, so readers can judge for themselves. Leave a check `unrecorded` rather than inventing a reason.

## Generated files
`data/index.csv` and `data/index.json` are generated. Never edit them by hand; regenerate them. If two pull requests conflict in the index, regenerate it after merging the YAML changes.

## License
By contributing, you agree that your data contributions are licensed under CC BY 4.0 (`LICENSE-DATA`) and code contributions under MIT (`LICENSE`). Quoted third-party text and cited figures remain under their original owners' rights and are not relicensed by this repo.
