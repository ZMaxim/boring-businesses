---
name: profile-interview
description: Use when a reader wants help choosing which boring business to pursue (build software for, operate, or buy into) and has not yet stated their constraints. Runs a short adaptive interview, keeps the profile with the user, and produces hard filters plus a shortlist from the catalog with why-not reasons.
---

# Profile interview

## Purpose
Turn "which of these businesses fits me?" into a structured profile, hard
filters, and a shortlist — without the catalog ever scoring suitability. The
catalog stays neutral; the matching happens against what the reader says
about themselves, in their own session.

## Privacy and security rules (non-negotiable)
- **The profile stays with the user.** It lives in the conversation, or in a
  file the user explicitly asks you to write on their own machine. Never
  transmit, upload, commit or publish it; never write it into this
  repository, an issue, or a pull request.
- **Ask only what changes a filter.** No name, email, address, employer,
  account identifiers or credentials — none of them filter niches. If the
  user volunteers personal details, do not repeat them into outputs or
  files beyond what the matching needs.
- **No fetching personal data.** Do not look the user up, scrape profiles,
  or pull anything about them from external sources. Everything in the
  profile comes from what they tell you in this interview.
- **No contact lists.** This skill never builds lists of operators or
  people to contact, and never messages anyone.
- If the user asks to share their profile (e.g. paste it into an issue),
  show them exactly what would be shared first and let them decide.

## The interview
Ask about **10–12 core questions, 15–20 total**, adaptive: follow up only
where an answer changes a filter, and stop when the shortlist stops
changing. Skip anything the user already stated. Each core question maps to
a hard filter:

1. **Mode** — build software for operators, operate the business yourself,
   or buy into an existing one? (Changes which fields matter most.)
2. **Capital** — how much can you put in, and what loss could you absorb?
   (Filters `startup_capex` / `working_capital` ranges.)
3. **Hours** — hours per week available, and is this a side project or the
   main thing?
4. **Income target and deadline** — what would make this worth it, by when?
5. **Geography and languages** — which region(s) can you actually reach and
   sell/operate in, in what language? (Picks the region row; never match
   against a region the user cannot reach.)
6. **Skills** — what can you build/do yourself (mobile apps, integrations,
   compliance workflows, sales, the trade itself)? (Maps to the catalog
   `skills` tags.)
7. **Credentials** — licences, certifications or trade experience you hold
   or could get. (Filters `regulation.level`.)
8. **Premises and vehicle** — space, vehicle, equipment you have or refuse
   to take on.
9. **Existing customer access** — do you already know operators in any
   niche, or have a channel to reach them? (Named niches/channels only —
   no people's names needed.)
10. **Sales appetite** — cold outreach, in-person visits, tenders,
    marketplaces: what will you actually do? (Maps to
    `customer_acquisition.discovery_channels`.)
11. **Risk tolerance** — regulated, seasonal, contract-heavy, platform-
    dependent: which risks are acceptable? (Maps to `regulation`,
    `seasonality`, `contract_length`.)
12. **Deal breakers and exit intent** — anything ruled out outright
    (sectors, physical work, employees, debt)? Building to hold, or to
    sell? (Maps to sector, `sale_multiple` relevance.)

Adaptive follow-ups, only when they move a filter: recurring-revenue
preference, software saturation tolerance (`few`/`some`/`crowded`), buyer
type preference (owner-operator vs institution), ticket-size preference,
team vs solo.

## Output
Produce, in the conversation (or a local file if asked):

1. **Profile** — the answers as structured fields, with anything unstated
   marked unstated, never guessed.
2. **Hard filters** — each filter traced to the answer that created it
   ("capital ≤ X → startup_capex ranges above X are out").
3. **Shortlist** — niches that pass the hard filters, each with the catalog
   evidence that supports the match (region row fields, with labels:
   `verified` / `estimate` / `unlabeled` / `unknown`) and source links from
   the entries.
4. **Why-not list** — notable niches filtered out and the exact filter that
   removed each. This is what makes the shortlist checkable.

## Matching rules
- Start from `data/index.csv` / `data/index.json` to narrow, then open the
  YAML entries of candidates and read the region evidence. Index coverage
  columns (`economics_filled`, `customer_acquisition_filled`,
  `pricing_filled`) are coverage, not quality or suitability scores.
- `unknown` is not a negative match: an unresearched field neither passes
  nor fails a filter — flag it as unknown in the shortlist entry.
- Operator counts are not comparable across niches (different definitions);
  read `operators.text`, do not sort or rank on `count`.
- Economics figures are planning-grade, differently defined per entry;
  present range, unit, basis and label, never as audited data, and never
  average or convert across regions/currencies.
- Rank only against the user's stated criteria, and say the ranking depends
  on those criteria. Never present a match as objectively best, and never
  write a suitability score back into the catalog.
- If no niche passes, say so and name the binding filter(s) — offer to
  relax a named filter rather than quietly widening the net.

## Handoff
A finished profile plus a chosen niche/region is the input to
`skills/market-entry/SKILL.md`. Hand over the profile as the user holds it;
do not store it anywhere for them unless they ask for a local file.
