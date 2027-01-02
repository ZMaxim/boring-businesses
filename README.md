# boring-businesses

**Browse and search the catalog: [zmaxim.github.io/boring-businesses](https://zmaxim.github.io/boring-businesses/)** — filter by region, sector, regulation and more, or sort by operator count. The site is a searchable view of the entries in this repo.

**[Roadmap](ROADMAP.md)** — what's coming next, and how to request a
niche, region or data field. Found a wrong figure or a dead source?
[Open an issue](../../issues/new/choose).

A sourced, agent-readable catalog of boring service businesses. Entries are files in this repo, not a database.

## What it is
A catalog of old, unglamorous service businesses, with the evidence for each one: how many operators there are, which software they already use, what operators complain about, where operators talk online (`subreddits`, with an honest audience label), the region's economics (typical ticket, purchase frequency, gross margin, startup capex, working capital, owner earnings, sale multiple, seasonality), how customers find operators and pay them (`customer_acquisition`: discovery channels, contract length, churn, payment terms, collection risk), and why the business counts as boring. Every operator-count, economics and customer-acquisition figure or claim links to its source. Incumbent software pricing is structured (`incumbent_pricing`: product, plan, price, currency as published, period, unit, source link, label, checked date; quote-only recorded as unknown), researched for all six regions — absent means not researched yet. Numbers inside pain-signal text do not each have a separate source link.

Entries are neutral. There are no suitability scores. Each entry can describe what building software for the niche involves (for example scheduling, routing, compliance records, payments or integrations), who pays, how regulated it is, and how crowded the software market is, so any reader can match niches against their own criteria. In the current catalog `buyer` (who decides on and pays for software used by the operator: `role`, `text`, `source_url`, `label`) is researched for 624 of 734 region rows and remains `unknown` in 110; most filled rows are `estimate`-grade vendor targeting rather than direct purchase statements. `regulation.level` and `software_saturation` are populated for the Canada, Brazil, Argentina, Germany and Japan rows and some newer US entries, but remain `unknown` in most US rows. Empty or `unknown` means not yet researched.

Economics figures are planning-grade estimates, not audited data. Each one names its source in its text (a cost guide, franchise disclosure summary, business-sale benchmark, public-company filing, or similar) and carries a label: `estimate` for a guide/range/planning figure, `unlabeled` for a sourced figure whose certainty was not established, `unknown` when no defensible figure was found. Definitions differ (a ticket per visit is not a ticket per month; a franchise startup cost is not an independent one; a public-company margin is not a small operator's), so economics figures are not comparable across entries. Read the text and its source before using a figure. Economics are researched for all six regions (Argentina in ARS, Germany in EUR, figures as published and dated in text); churn, owner earnings and gross margin remain thin where the evidence is thin. Figures are never copied from another region's row. The index carries only `economics_filled` (how many of the 8 economics fields have evidence) and `seasonality`, not the figures themselves. Customer-acquisition fields follow the same evidence pattern (sourced text, `estimate`/`unlabeled`/`unknown`); churn in particular is mostly `unknown`, and retention/tenure proxies keep their own basis instead of being converted into churn rates. The index carries `customer_acquisition_filled` (0-5) as coverage only.

## Skills for agents (and humans)
Procedures in [`skills/`](skills/), one folder each:

- [`add-business`](skills/add-business/SKILL.md) — add a niche with sourced evidence.
- [`add-region`](skills/add-region/SKILL.md) — add a whole region, complete-schema, in one pull request.
- [`profile-interview`](skills/profile-interview/SKILL.md) — a short interview that turns a reader's constraints into hard filters and a shortlist with why-not reasons. The profile stays with the user; nothing personal is fetched, transmitted or committed.
- [`market-entry`](skills/market-entry/SKILL.md) — a starter brief for a chosen niche/region from catalog data only, unknowns named.

What the site and skills collect: nothing personal — see [SECURITY.md](SECURITY.md).

## Who it's for
Solo developers, entrepreneurs, people considering buying into a business, and the AI agents they use to explore ideas. The same neutral entries can be read for software, for starting an operating business, or for understanding a trade before a purchase. Readers bring their own goals; the catalog does not say which niche is right for anyone.

## What "boring" means
A boring business is an old, unglamorous service business that customers pay for out of need, with steady demand, run by operators. Each entry is checked against five points:

1. **Unglamorous**: nobody dreams of doing it; not lifestyle, creative or status work.
2. **Needed rather than wanted**: people pay because they must (breakdown, regulation, hygiene, safety, death, storage), not for fun or image.
3. **Steady demand**: does not follow trends or hype. Seasonal is fine; fad-driven is not.
4. **Physical, local, recurring or compliance-driven** (usually).
5. **Run by tradespeople or operators**, not tech or creative founders.

**Boring** passes all five, or is only mildly short on one. **Borderline** fails one clearly. **Not boring** fails two or more.

## How to use it with an agent
Point your agent at this repo and tell it what you care about:

```
Read AGENTS.md, then match niches to my skills: <your skills, e.g. mobile apps, integrations, compliance workflows>.
I care about: <e.g. recurring revenue, light regulation, my country>. Show the evidence and sources for each pick.
```

## Data format
- `data/niches/<slug>.yaml`: one file per niche. The source of truth.
- `data/index.csv` and `data/index.json`: one flat row per niche and region, for quick filtering. Generated from the YAML files; do not edit by hand.
- `schema/niche.schema.json`: every field and its allowed values.
- `skills/`: procedures an agent can follow. Each skill lives in its own folder, starting with `skills/add-business/SKILL.md`. More skills may be added later.
- `AGENTS.md`: how an agent should read, filter and extend the catalog.

Facts that are true of the niche everywhere, such as the name, sector, skills and boring checks, sit at the top of the file. Facts that vary by country, such as operator counts, sources, incumbent software, pain signals, regulation, buyer, recurring revenue, software saturation, economics and customer acquisition, live under `regions`. Region keys are ISO country codes (`US`, `CA`, `BR`) or a named region (`North America`). Most current counts describe the United States. Other regions are added only when there is sourced evidence for them. If software or pain evidence was recorded for a niche without a country, it stays at the top level and is not copied into each region as if it were confirmed there. Furniture lifting uses that pattern: `IL`, `DE`, `GB` and `US` hold the country notes from the source, and the shared software list and Dutch customer review stay at the top level. No NL region was added for that customer review.

An empty field or `unknown` means "not yet researched", not "no". An operator count labeled `unlabeled` has a source, but certainty was not established. `verified` is reserved for a count checked on the cited source that is not a modeled or secondary figure; a source page using the word "verified" is not enough. `estimate` is used only when the source text itself says estimate. A small number of counts are labeled `verified` (checked on the cited Statistics Canada or association source). Operator counts are not comparable across entries: definitions mix employer establishments, all businesses, directory listings and association members, and `operator_count` in the index drops that context. Read `operators.text` before sorting.

Most entries currently have one pain signal, often a single anecdote, and many of those links are Reddit threads. A pain signal may list several URLs when more than one page was recorded.

## Contributing
Open a pull request with sources, following the evidence rules in [CONTRIBUTING.md](CONTRIBUTING.md). To add a niche, use [skills/add-business/SKILL.md](skills/add-business/SKILL.md). Every pull request is checked automatically: required fields, allowed values, a source link for every number, no duplicates, and an up-to-date index.

## License
The catalog compilation is licensed under [CC BY 4.0](LICENSE-DATA), so others can reuse it with credit. Code is licensed under [MIT](LICENSE). Quoted third-party text and cited figures remain under their original owners' rights and are not relicensed by this repo.

## Limits
Research notes, not business advice. Counts describe the region named on the entry; most current figures are for the United States. Sources were read at the time each entry was written and may change. The catalog does not record a research date for each entry.
