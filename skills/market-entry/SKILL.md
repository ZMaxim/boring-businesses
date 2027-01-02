---
name: market-entry
description: Use when a reader has picked a niche and region from this catalog (often after the profile-interview skill) and wants a starter brief for entering that market — market size, buyer, pain-based message angles, incumbents and pricing, ticket anchor, channels, seasonality and contract terms — built only from catalog data, with unknowns named.
---

# Market-entry starter brief

## Purpose
Turn one catalog entry (niche + region) into a starter brief a reader can
act on: how big the operator market is, who buys, what hurts, who already
serves them and at what price, what a sale looks like, and how operators
are reached. The brief reads **only catalog data** (plus the reader's own
profile, if they bring one). It does not invent the numbers the catalog
does not have — gaps are named as unknowns with what would close them.

Run `skills/profile-interview/SKILL.md` first if the reader has not stated
their mode (build software / operate / buy in), capital, geography and
constraints; the brief's emphasis depends on the mode.

## Privacy and security rules (non-negotiable)
- **Catalog data and the user's own words only.** Never fetch, scrape or
  assemble personal data about operators or anyone else; no contact lists,
  no emails/phone numbers, no messaging or outreach performed by this
  skill.
- The user's profile stays with the user: use it in-session, never
  transmit, commit or publish it, and never write it into this repository.
- No credentials, API keys, sign-ups, paid credits or trials to fill a gap.
  A gap that needs one stays an unknown in the brief.
- Message angles are drafts for the reader to use or discard — this skill
  does not post, send or publish anything.

## Inputs
- The niche YAML (`data/niches/<slug>.yaml`), the chosen region row, and
  the index row for coverage counts.
- The reader's profile/filters, if provided.
- Top-level `incumbent_software` / `pain_signals` only as niche-level
  evidence, labelled as not confirmed for the region — never presented as
  region facts.

## Brief structure
1. **Market** — operator count with its definition, year, label and source
   (`operators.text`, not just `count`); what the count includes/excludes;
   sector and boring verdict with any failed/mild checks named.
2. **Buyer** — `buyer` role/text/label: who decides and pays, and how
   strong the evidence is (`verified` direct evidence vs `estimate` vendor
   targeting vs `unknown`). If unknown, say who the buyer is *not yet
   established* to be — do not guess a role.
3. **Pain and message angles** — `pain_signals` with flags weighed
   (`no-operator-complaint`, `vendor-seeded`, `customer-side`, `old`,
   `paraphrase` all lower the weight; most entries have a single anecdote —
   say so). Draft 2–3 message angles that quote or paraphrase the recorded
   pain, each traced to its signal and link. Angles must not claim results,
   customers or figures the catalog does not record.
4. **Incumbents and pricing** — `incumbent_software` names plus the
   structured `incumbent_pricing` entries: product, plan, price as
   published in the region's currency, period/unit, label, `checked` date.
   Quote-only entries are named as quote-only (hidden pricing is itself a
   signal). Absent pricing block = not researched yet, stated as such.
   Never convert currencies or borrow another region's price.
   `software_saturation` with its value or `unknown`.
5. **Ticket anchor and economics** — `typical_ticket` (unit stated),
   `purchase_frequency`, and the economics fields relevant to the mode
   (software: ticket/frequency/contract; operate/buy: capex, working
   capital, owner earnings, sale multiple, gross margin), each with range,
   basis, label and source. Planning-grade, not audited; definitions
   differ per entry.
6. **Channels** — how operators' customers find them
   (`customer_acquisition.discovery_channels`) and where operators talk
   (`subreddits` with honest audience labels). If a distribution-channels
   layer exists in the schema, use it for reaching operators; if it does
   not, name associations/events/publications/registries as a gap rather
   than presenting proxies (buyer, subreddits, incumbent names) as a
   distribution plan.
7. **Terms and timing** — `contract_length`, `payment_terms`,
   `collection_risk`, `churn` (period/basis, or unknown — never a
   converted proxy), `seasonality`, `regulation` level/note,
   `recurring_revenue`.
8. **Unknowns and next research** — every field above that is `unknown`,
   quote-only or absent, listed with what evidence would close it (e.g.
   "buyer unknown: needs a named operator purchase statement in-region";
   "search keywords/CPC and sales-cycle/CAC benchmarks are not catalog
   fields"). This section is mandatory, even when short.
9. **Fit against the profile** (only if a profile was provided) — where
   the niche passes/fails the reader's hard filters, traced to answers.
   No suitability score, no objective "best niche" claim.

## Rules
- Every figure in the brief carries its label and source link from the
  entry. A number without a catalog source does not go in.
- `unknown` means not researched, not "no" — phrase it that way.
- Do not sort or compare operator counts or economics figures across
  niches/regions as if definitions matched.
- Keep the brief in the conversation or a local file the user asks for.
  Nothing is committed to this repository; catalog corrections the brief
  surfaces go through the normal pull-request flow
  (`skills/add-business/SKILL.md` evidence rules).
