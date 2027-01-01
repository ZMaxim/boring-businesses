# Roadmap

Where this catalog is heading. Items are listed roughly in the order we
expect to work on them, but **the order may change** and there are no
promised dates. Something missing? [Open an issue](../../issues/new/choose)
— requests that fit the catalog's scope get added here.

## Now

- **Incumbent software pricing, Germany.** What operators actually pay
  for the software they already use — product, plan, price, currency,
  billing period and source, per niche and region. The pricing schema is
  done; US pricing is in (113 niches, 357 entries), Canada pricing is in
  (115 niches, 382 entries), Brazil pricing is in (117 niches, 343
  entries), Argentina pricing is in (103 niches, 245 entries), and
  Germany pricing is in this pass: 112 niches gained structured pricing
  (82 with at least one priced entry, 362 entries — 109 verified from
  the vendor's own pricing page, 87 unlabeled from
  aggregators/comparisons, 166 quote-only recorded as unknown;
  currencies as published, mostly EUR, never converted). Quote-only
  ("contact sales") pricing is recorded as such, never guessed. Japan
  is next, the last region.

## Next

- **Incumbent software pricing for Japan.** The same structured pass
  as the US, Canada, Brazil, Argentina and Germany, in Japan's own
  currency, never copied or converted from another region.
- **Buyer verification for Canada, Brazil, Argentina, Germany and Japan.**
  The US pass verified who actually buys in 106 of 118 niches; the other
  regions get the same primary-source check.
- **Argentina and Germany economics + customer-acquisition backfills.**
  Both regions shipped before our rule that a new region must include
  per-niche economics (in local currency) and customer acquisition, so
  those fields are still mostly unknown there.
- **Skills, in one task and one pull request.** Add-region (document the
  region-scanning workflow so adding a region is repeatable by
  contributors), beginner profile-interview and market-entry starter
  skills, gated by the security check below.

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
- **Security check.** Verify the catalog and its skills never fetch or
  store anything personal from users. This gates the skills below.
- **Profile-interview and market-entry skills** are part of the combined
  skills task above (profile stays with the user; market entry reads
  only catalog data).
- **New region: United Kingdom (UK / GB).** Full scan of every niche,
  shipping complete — per-niche economics (local currency), customer
  acquisition, distribution channels and entry barriers included.
- **New region: Australia.** After the United Kingdom. Same complete
  package: economics, customer acquisition, distribution channels and
  entry barriers.

## Done recently

- Operator pain signals for all regions (Canada, Brazil, Germany,
  Argentina, Japan and the US): real, sourced operator complaints, not
  generic market commentary.
- Incumbent software pricing schema, plus US, Canada, Brazil, Argentina and Germany pricing
  (see Now for the counts).
- SEO basics for the site: sitemap, robots file and the Search Console
  verification file.
- Operator counts for all six regions (how many businesses actually
  exist per niche, from primary registers where they exist).
- US buyer verification (106/118 verified).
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
