# AGENTS.md

Read this first. It tells an AI agent how this catalog is laid out, how to find niches that match the reader's own skills or goals, and how to add a niche.

## What this is
A catalog of boring businesses: old, unglamorous service businesses, with sourced evidence for each one. Entries are neutral and descriptive. There are no suitability scores, because every reader brings different skills, time and goals. Match niches against what the reader tells you about themselves. The catalog can be used by solo developers, entrepreneurs, and people considering buying into a business. Region entries include economics (ticket, frequency, gross margin, startup capex, working capital, owner earnings, sale multiple, seasonality) as sourced, planning-grade estimates; see the economics field below.

## Layout
| path | what it is |
|---|---|
| `data/niches/<slug>.yaml` | one file per niche; the source of truth |
| `data/index.csv`, `data/index.json` | one flat row per niche and region, for quick filtering; generated, never hand-edited |
| `schema/niche.schema.json` | fields and allowed values |
| `scripts/validate.py` | checks all niche files |
| `scripts/build_index.py` | regenerates the index (`--check` verifies it is current) |
| `skills/<skill-name>/SKILL.md` | one folder per skill: `add-business` (add a niche), `add-region` (full region scan), `profile-interview` (reader constraints → filters/shortlist, profile stays with the user), `market-entry` (starter brief from catalog data) |
| `SECURITY.md` | what the site/skills collect (nothing personal) and the gating rules |
| `CONTRIBUTING.md` | rules for pull requests |

## Fields
Top-level facts apply to the niche everywhere:
- `sector`: what kind of business.
- `skills`: what building software for this niche involves, e.g. scheduling, routing, compliance records, payments & billing, integrations, mobile field app.
- `boring`: five checks (`unglamorous`, `needed_not_wanted`, `steady_demand`, `physical_local_recurring_or_compliance`, `run_by_operators`), each pass, mild, fail or unrecorded, plus `verdict` (Boring, Borderline, Not boring) and `reason`.
- `subreddits`: Reddit communities relevant to the niche, operator communities first, each with `name` (r/Example), `url`, `audience` (operators, mixed, customers, unknown) and a `note` saying who actually posts there. Never present a customer/DIY subreddit as an operator community, never invent a subreddit name, and record no subscriber counts (they go stale). Empty means none found or not yet researched.
- Optional top-level `incumbent_software` and `pain_signals`: evidence recorded for the niche when the source did not tie it to one region. Do not treat that evidence as confirmed in every region.

Region-specific facts live under `regions`, keyed by ISO country code or a named region:
- `operators`: `count` (a plain number when the source gives one figure, otherwise null), `text` (the count with source, year and definition), `source_url`, `label` (verified, estimate, unlabeled, unknown). Counts are not comparable across entries; read `text` rather than sorting on `count`.
- `incumbent_software`: software operators already use in that region (names/context; prices live in `incumbent_pricing`).
- `incumbent_pricing`: optional structured list (cap 12), researched for all six regions; absent/empty = not researched yet. Each entry: product, plan, price/price_high, currency as published, period, unit, source_url, label, checked date. `verified` only from the vendor's own pricing page; aggregators/comparison pages `unlabeled` at best; quote-only is price null + label `unknown` + note + checked date. Never copy/convert across regions or currencies. Index `pricing_filled`/`pricing_unknown` are coverage; `price_min_monthly` (lowest paid monthly entry, free plans excluded)+`pricing_currency` are native-currency only and not comparable across currencies.
- `pain_signals`: operator complaints or workarounds, with `urls` (a list) and `flags` (paraphrase, old, vendor-seeded, customer-side, no-operator-complaint, mostly-positive). Weigh flagged signals lower.
- `buyer`: who decides on and pays for software used by the operator in this region: `role` (owner-operator, business-owner, manager, franchise-hq, institution, association-board or unknown), `text` with the specifics, `source_url`, and `label` (verified, estimate, unlabeled or unknown). Not the operator's customer.
- `regulation.level`: light, moderate, heavy or unknown, with a `note`.
- `recurring_revenue`: yes, partly, no or unknown.
- `software_saturation`: few, some, crowded or unknown.
- `customer_acquisition`: five sourced-text fields (`discovery_channels`, `contract_length`, `churn`, `payment_terms`, `collection_risk`), each `{text, source_url, label}` with the same label rules as economics. "No contract / per-job" is a sourced answer, not `unknown`. Churn is mostly `unknown`; retention/tenure/dropout proxies keep their own basis and must not be converted into churn rates or compared across entries. All six regions researched; churn remains mostly `unknown` everywhere. Never copy acquisition evidence from one region into another.
- `economics`: `currency` plus seven metrics (`typical_ticket`, `purchase_frequency`, `gross_margin`, `startup_capex`, `working_capital`, `owner_earnings`, `sale_multiple`), each `{text, source_url, label}`, and `seasonality` (`{level: none|moderate|strong|unknown, note, source_url}`). The text carries the range, unit, year, definition/basis and source name; `estimate` is a guide/range/planning figure, `unlabeled` a sourced figure of unestablished certainty, `unknown` means no defensible figure (text starts with "unknown", `source_url` null). Figures are not comparable across entries and must not be sorted or averaged; franchise, vendor, public-company and broader-category figures say so in their text. All six regions' economics are researched (Argentina in ARS, Germany in EUR, as published); churn/owner-earnings/gross-margin fields stay thin where evidence is thin. Never copy an economics figure from one region into another.

A region may also have a `note` when software or pain evidence was not recorded for that region.

Empty or `unknown` means not yet researched, not "no". `unlabeled` means a sourced count whose certainty was not established. `verified` is not used just because a source page says "verified".

## Finding niches for a reader
1. Ask, or read from context, what the reader can do and wants: skills (e.g. mobile apps, integrations, compliance workflows), markets or regions they can reach, tolerance for regulation, whether they want recurring revenue, and any constraints they mention. A reader considering buying a business may care about operator counts, regulation, economics and how operators already work; do not invent financial figures the catalog does not have, and present economics figures with their label, basis and source, not as audited data.
2. Start from `data/index.csv` to narrow by fields that are actually populated: `region`, `boring_verdict`, `sector`, and `skills` where present. Do not treat `unknown` `buyer`, `unknown` `regulation`, `unknown` `software_saturation` or `unknown` `recurring_revenue` as a negative match; `buyer` is researched for most rows (unknown where no region source named the buyer); the other fields are populated for Canada, Brazil, Argentina, Germany and Japan rows and some newer US entries but mostly unresearched in older US rows. Do not sort `operator_count` as if the figures were comparable; open the YAML and read `operators.text`. The index `economics_filled` (0-8) and `customer_acquisition_filled` (0-5) columns are coverage, not quality or suitability scores; `seasonality` is the only economics value in the index.
3. Open the YAML files of the candidates and read the evidence for the relevant region: operator count and its label, incumbent software, pain signals and their flags, economics and customer-acquisition evidence with their labels and bases, and the boring checks. Most entries have one pain signal, often a single anecdote.
4. Match niches to the reader's own criteria, and say which evidence supports each match. Do not present a match as objective; it depends on the reader.
5. Cite the source links from the entries. Say when a field is unknown, a count is an estimate, a count is unlabeled, or a pain signal is a paraphrase.

## Skills
- Choosing a niche: `skills/profile-interview/SKILL.md` (interview → hard filters → shortlist with why-not reasons; the profile stays with the user, never transmitted or committed).
- Entering a chosen niche/region: `skills/market-entry/SKILL.md` (starter brief from catalog data only, unknowns named; no contact lists or outreach).
- Adding a niche: `skills/add-business/SKILL.md`. Adding a region: `skills/add-region/SKILL.md`.
- Privacy/security gating for all of the above: `SECURITY.md`.

## Adding a niche
Follow `skills/add-business/SKILL.md`. In short: dedupe against names and aliases, apply the boring test, gather sourced evidence for the region you researched, write one file in `data/niches/`, run `python3 scripts/build_index.py`, then `python3 scripts/validate.py`. Contribute through a pull request.

## Rules
- Never invent numbers, software names, quotes or links.
- Do not add suitability ratings or personal judgments.
- Do not copy a figure from one region into another.
- Do not edit `data/index.csv` or `data/index.json` by hand.
- Use free public sources only, read by hand. No scraping, sign-ups or contacting people.

## Adding a region

**Adding a region means researching the whole region row** — follow `skills/add-region/SKILL.md`. A new region ships complete in one pull request: every block the schema carries (`operators`, `incumbent_software`, `incumbent_pricing`, `pain_signals`, `buyer`, `regulation`, `recurring_revenue`, `software_saturation`, `economics` in the region's currency, `customer_acquisition`, plus any layer added since, such as distribution channels or entry barriers) researched with the same evidence rules as every other field. Do not ship a region with a whole block `unknown`/absent; individual fields may stay `unknown` only where no defensible source exists for that niche. Never copy figures, prices or currencies from another region.
