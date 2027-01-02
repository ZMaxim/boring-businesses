# Roadmap

Where this catalog is heading. Items are listed roughly in the order we
expect to work on them, but **the order may change** and there are no
promised dates. Something missing? [Open an issue](../../issues/new/choose)
— requests that fit the catalog's scope get added here.

## Now

- **Distribution-channels layer** (see Later for scope). Schema first, so
  the United Kingdom and Australia scans ship with it included.

## Next

- **Entry barriers as structured data** (see Later for scope), likewise
  before the next region scan.

## Later

- **Distribution-channels layer.** How you actually reach the operators
  in each niche — associations, trade press, platforms, events — as
  neutral catalog data, not a private overlay.
- **Entry barriers as structured data.** Licensing requirements,
  gatekeepers, platform dependence, sales-cycle / time-to-first-customer
  bands, numeric startup-cost and working-capital filters, demand
  predictability, maintenance intensity, compounding/reinvestment
  mechanism, and status/ego aversion (a competition proxy: businesses
  people are embarrassed to run attract fewer entrants), so
  "why is nobody doing this?" becomes answerable from the data.
- **New region: United Kingdom (UK / GB).** Full scan of every niche,
  shipping complete — per-niche economics (local currency), customer
  acquisition, distribution channels and entry barriers included.
- **New region: Australia.** After the United Kingdom. Same complete
  package: economics, customer acquisition, distribution channels and
  entry barriers.

## Done recently

- Skills, in one pull request: `add-region` (complete-schema region scan),
  `profile-interview` (profile stays with the user) and `market-entry`
  (brief from catalog data only), gated by the security check — the site
  collects nothing personal (no analytics, forms, cookies or storage; it
  fetches only the catalog index) and the gating rules are published in
  `SECURITY.md`.

- Germany economics + customer-acquisition backfill: 574 of 1,428
  fields filled across 119 niches (268 verified, 120 estimate,
  186 unlabeled), EUR figures as published; churn (1/119), owner
  earnings and gross margin remain thin. Argentina's backfill is also
  done: 480 of 1,428 fields filled (264 verified, 54 estimate,
  162 unlabeled), ARS figures dated in text.

- Operator pain signals for all regions (Canada, Brazil, Germany,
  Argentina, Japan and the US): real, sourced operator complaints, not
  generic market commentary.
- Incumbent software pricing for all six regions (US, Canada, Brazil,
  Argentina, Germany, Japan), plus the pricing schema.
- Three new niches added at reader request — print-on-demand,
  digital-products-online-courses and airbnb-rental-arbitrage — each
  across all six regions with economics, customer acquisition and
  incumbent pricing; all three are honestly recorded as "Not boring"
  against the five checks. Catalog is now 122 niches / 734 region rows.
- SEO basics for the site: sitemap, robots file and the Search Console
  verification file.
- Operator counts for all six regions (how many businesses actually
  exist per niche, from primary registers where they exist).
- US buyer verification (106/118 verified), Canada buyer verification
  (38/122 verified), Brazil buyer verification (17/122 verified) and
  Argentina buyer verification (6/122 verified) and Germany buyer
  verification (31/122 verified) and Japan buyer verification
  (48/122 verified; every promoted source opened and audited, weak
  snippet-based promotes demoted to estimate).
- Searchable site: <https://zmaxim.github.io/boring-businesses/>

## How to request something

Open an issue using one of the templates:

- **Request a niche or region** — a business type or country we don't cover.
- **Request a data field** — a question the catalog can't answer yet
  (entry barriers started exactly this way).
- **Data correction** — a wrong figure, a dead source, or a label that
  overstates its evidence.

Every number in this catalog needs a source that supports that exact
figure, so requests that include sources move fastest.
