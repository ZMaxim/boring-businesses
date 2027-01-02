---
name: add-business
description: Use when asked to add a boring business (an old, unglamorous service trade such as storage, laundromats, movers or furniture lifting) to this catalog, or to check whether one is already listed. Produces one evidence-backed file in data/niches/ and a regenerated index.
---

# Add a business to the catalog

## Purpose
Add one boring-business niche to the catalog, in the same shape and with the same evidence standard as the entries already there. The catalog helps people find old service businesses and see the evidence about each one: how many operators there are, which software they use, and what operators complain about. Keep every entry neutral and descriptive. Do not rate how suitable a niche is for any particular person; readers match niches against their own skills or goals.

## Where things live
- `data/niches/<slug>.yaml`: one file per niche. This is the source of truth.
- `data/index.csv`, `data/index.json`: generated from the YAML files. Never edit them by hand.
- `schema/niche.schema.json`: the field definitions and allowed values.
- `scripts/validate.py`: checks every niche file.
- `scripts/build_index.py`: regenerates the index. `--check` fails if the index is out of date.
- Other skills, if present, live in `skills/<skill-name>/SKILL.md`.

## Entry format
Copy an existing file as a template. Top-level fields apply to the niche everywhere:

| field | what goes in it |
|---|---|
| slug | lowercase words joined by hyphens; must equal the file name |
| name | short name of the business, e.g. "Moving companies" |
| aliases | other names people use, e.g. "movers"; `[]` if none |
| sector | one value from the sector list in the schema |
| skills | what building software for this niche involves, from the schema list (scheduling, routing, compliance records, payments & billing, integrations, mobile field app, ...). Only tags the evidence shows. `[]` if not known. |
| boring.checks | the five checks below, each `{result: pass \| mild \| fail \| unrecorded, reason}` |
| boring.verdict | `Boring`, `Borderline` or `Not boring` |
| boring.reason | one short line naming which checks fail or are mild |
| subreddits | list of `{name, url, audience, note}`: verified Reddit communities, operator communities first; `audience` is operators, mixed, customers or unknown; `[]` if none exists |

Facts that vary by country go under `regions`, keyed by ISO 3166-1 alpha-2 country code (`US`, `GB`, `DE`) or a named region (`North America`) when the source covers that named area. Do not use a combined key such as `UK` or a list of countries:

| field | what goes in it |
|---|---|
| operators.count | plain number when the source gives one figure, or `null` if the count is a range or unknown. Do not treat this number as comparable across niches. |
| operators.text | the count as text, with who counted it, the year, and what it counts (employer establishments, all businesses, listings). Start with "unknown" if no credible figure exists. |
| operators.source_url | link to the page that states the count, or `null` if there is no number |
| operators.label | `verified` only when the count was checked on the cited source and is not a modeled or secondary figure; a source page using the word "verified" is not enough. `estimate` only when the source text itself says estimate. `unlabeled` when there is a sourced figure but certainty was not established. `unknown` when there is no credible figure |
| incumbent_software | software products operators actually use in that region, as written (names/context; prices go in incumbent_pricing) |
| incumbent_pricing | list of {product, plan, price, price_high, currency, period, unit, billing_note?, note?, source_url, label, checked}. verified only from vendor's own pricing page; aggregators/comparison pages unlabeled at best; quote-only = price null, label unknown, note + checked date. Never copy/convert across regions/currencies. Entry + one mid plan per product, free = 0. Absent = not researched. |
| pain_signals | list of `{text, urls, flags}`: a real owner complaint, forum thread, manual workaround, or 1–3 star software review. `urls` is a list of the pages cited; use more than one link when the text cites several threads |
| buyer | who decides on and pays for software used by the operator in this region: `role` (owner-operator, business-owner, manager, franchise-hq, institution, association-board, unknown), `text`, `source_url`, `label`. Unknown shape below if not researched. |
| regulation | `{level: light \| moderate \| heavy \| unknown, note}` |
| recurring_revenue | `yes`, `partly`, `no` or `unknown`: whether operators earn recurring revenue |
| software_saturation | `few`, `some`, `crowded` or `unknown`: how many established products serve the niche |
| customer_acquisition | `{discovery_channels, contract_length, churn, payment_terms, collection_risk}`, each `{text, source_url, label}` with the economics label rules. Discovery names primary channels and paid-lead dependence where sourced; contract length may be a sourced "no contract / per-job"; churn needs period and basis (proxies keep their basis, never converted); payment terms state when operators actually get paid; collection risk describes late payment/bad debt/chargebacks and remedies in text. |
| economics | `{currency, typical_ticket, purchase_frequency, gross_margin, startup_capex, working_capital, owner_earnings, sale_multiple, seasonality}`. Each metric is `{text, source_url, label}`: text states range, unit, year, definition/basis and source name; label is `estimate` (guide/range/planning figure), `unlabeled` (sourced, certainty unestablished) or `unknown` (text starts with "unknown", `source_url: null`). `seasonality` is `{level: none\|moderate\|strong\|unknown, note, source_url}`. Say in the text when a figure is franchise-based, vendor-published, public-company or broader-category. Never average sources into a synthetic figure, and never copy economics from another region. |

Unknown buyer shape (use the region key in the text):

```yaml
buyer:
  role: unknown
  text: 'unknown: software buyer not yet researched for US'
  source_url: null
  label: unknown
```

Pain flags: `paraphrase`, `old`, `vendor-seeded`, `customer-side`, `no-operator-complaint`, `mostly-positive`.

Do not copy a figure, software list, pain signal, economics figure or customer-acquisition evidence from one region into another. If software or pain evidence was recorded without a country, put it at the top level and add a region `note` saying it is not confirmed for that region. If you only researched one region, add only that region key.

## Boring test
A boring business is an old, unglamorous service business that customers pay for out of need, with steady demand, run by operators. Check a niche against five points:
1. **unglamorous**: nobody dreams of doing it; not lifestyle, creative or status work.
2. **needed_not_wanted**: people pay because they must (breakdown, regulation, hygiene, safety, death, storage), not for fun or image.
3. **steady_demand**: does not follow trends or hype. Seasonal is fine; fad-driven is not.
4. **physical_local_recurring_or_compliance**: usually physical, local, recurring or compliance-driven.
5. **run_by_operators**: run by tradespeople or operators, not tech or creative founders.

Verdicts: **Boring** passes all five, or is only mildly short on one. **Borderline** fails one clearly, or is mildly short on two or more. **Not boring** fails two or more.

## Evidence rules
- Every number needs a source link in the same file. No link, no number.
- Complaints should be real, verbatim quotes with a link where you can read the page. If the text is not a verbatim quote, add the `paraphrase` flag.
- Flag a thread `vendor-seeded` if the poster or a commenter promotes their own product, or the text is vendor-authored. Flag it `old` if it is more than about two years old, and give its date in the text.
- Customer complaints are not operator complaints. If you use one, add the `customer-side` flag.
- Never invent numbers, software names, quotes or links. Leave the field empty, `null` or `unknown`.
- Neutral fields (`skills`, and each region's `buyer`, `regulation`, `recurring_revenue`, `software_saturation`, `economics`, `customer_acquisition`) are filled only when the evidence in the entry supports them. Economics figures are planning-grade estimates: name the source and basis in the text, and leave a metric `unknown` rather than using a figure you cannot source.

## Allowed sources
- Free public pages, read one at a time like a person.
- Official statistics and trade-association pages for counts, for the region being recorded.
- Owner subreddits and trade forums.
- Capterra, G2, Software Advice and app store pages, read by hand.
- Apple's public review feed.

## Forbidden methods
- Sign-ups, accounts, paid credits or trials, API keys.
- Bulk scraping, crawlers, or automated pulls of many pages.
- Messaging, posting, or contacting people.
- Getting around a site's terms that ban automated access. Reading a page by hand is fine.

## Procedure
1. **Dedupe.** Search `data/index.csv` and `data/niches/` for the niche name and its synonyms (e.g. movers, moving, removals), including aliases. If it is already there, do not add a file. Report the existing entry instead. If the niche exists but the requested region is missing, add that region to the existing file rather than creating a second file. If it is a sub-type of an existing entry, say so, and add it only if it is a distinct operator type.
2. **Define the niche and apply the boring test.** Write down what the operator does and which region the sources describe. Score the five checks. Only a Boring verdict is added by default: if it is Borderline or Not boring, do not add it unless the requester asks for it anyway; report the verdict and the checks it fails.
3. **Count.** Find a credible operator count for that region. Record the source, year and definition. Use `verified` only if the count was checked on the cited source and is not a modeled or secondary figure. Use `estimate` only if the source text itself says estimate. Otherwise use `unlabeled` when there is a figure, or `unknown` when there is not. If sources disagree, give the range and say why.
4. **Software.** Find the products operators use in that region, from vendor pages, comparison pages or owner threads. Record their published pricing in `incumbent_pricing` from each vendor's own pricing page where possible (checked date mandatory); quote-only products get an unknown entry, not silence.
5. **Pain.** Find an owner complaint, a workaround, or a bad software review. Prefer owner voice over vendor copy. Open the linked page and copy the quote exactly if you can. If the note cites several threads, record every link in `urls`.
6. **Subreddits.** Find the subreddit(s) where operators of this business actually talk, verifying each exists; label `audience` honestly (operators, mixed, customers, unknown) and note caveats. No subscriber counts. Leave empty if none exists rather than inventing one.
7. **Economics.** For the region you researched, look for typical ticket (with unit), purchase frequency, gross margin (with definition), startup capex (franchise vs independent, real estate in or out), working capital, owner earnings/SDE, sale multiple (basis stated) and seasonality. Business-sale benchmarks, cost guides, franchise disclosure summaries, trade associations and public filings are typical sources. Record each figure's text with range, unit, year, basis and source name, labelled `estimate` or `unlabeled`; leave it `unknown` when no defensible figure exists. Do not combine sources into an average.
8. **Customer acquisition.** For the region you researched, look for how customers find operators (search, recommendations, tenders, contracts, marketplaces/paid leads, walk-in, referral networks), typical contract length and cancellation, churn/retention with period and basis, payment terms, and collection risk/remedies. Industry reports, trade associations, franchise summaries and operator forums are typical sources; name vendor/franchise material as such. Leave a field `unknown` rather than converting a proxy into a rate.
9. **Neutral fields.** Fill `skills` and the region's `buyer`, `regulation`, `recurring_revenue` and `software_saturation` only where the evidence you gathered supports them. Otherwise leave `unknown` (for `buyer`: role unknown, text starting 'unknown', source_url null, label unknown).
10. **Write one file** `data/niches/<slug>.yaml` using the format above. Do not change existing files unless the requester asks, or you are adding a region to an existing niche.
11. **Regenerate and check.** Run `python3 scripts/build_index.py`, then `python3 scripts/validate.py` and `python3 scripts/build_index.py --check`. Fix any error.
12. **Report** the new entry, whether it was added or already present, which region was recorded, and anything left unknown. If you are contributing from outside, open a pull request; do not push to the main branch.

## Final checklist
- [ ] Checked the catalog for the niche and its synonyms first.
- [ ] Slug equals the file name; sector is from the allowed list.
- [ ] Region-specific facts sit under the region the sources describe.
- [ ] Count has a source link, year and definition, or says unknown; labelled verified, estimate, unlabeled or unknown.
- [ ] Real software names only.
- [ ] Pain signals list every cited page in `urls`; quotes are verbatim; paraphrases, old threads, vendor-seeded threads and customer reviews are flagged.
- [ ] All five boring checks recorded; verdict matches the checks; `boring.reason` names any failed or mild checks.
- [ ] Neutral fields filled only from evidence; nothing invented.
- [ ] Every economics figure has a source link, unit, year and basis in its text, or is `unknown`; franchise/vendor/public-company/category-proxy figures say so.
- [ ] Customer-acquisition fields are sourced or `unknown`; churn carries period and basis and no proxy was converted into a churn rate.
- [ ] No suitability rating or personal judgment in the entry.
- [ ] Only free public pages read by hand; no sign-ups, paid credits, bulk scraping or contacting people.
- [ ] If this adds a region: `skills/add-region/SKILL.md` was followed — the whole region row is researched for every niche (all schema blocks, economics in region currency), no block is all `unknown`/absent, and no figure, price or currency was copied from another region.
- [ ] Index regenerated; validator passes; existing files unchanged except for an added region when that was the task.

## Adding a region

Follow `skills/add-region/SKILL.md`. **Adding a region means researching the whole region row** — every block the schema carries (operators, incumbent software and pricing, pain signals, buyer, regulation, recurring revenue, software saturation, per-niche `economics` in the region's currency, `customer_acquisition`, plus any layer added since) for every niche, shipped complete in one pull request. Do not ship a region with a whole block `unknown`/absent; individual fields may stay `unknown` only where no defensible source exists for that niche. Never copy figures, prices or currencies from another region.
