# Security and privacy

What this catalog and its skills collect, in plain words: **nothing
personal from readers.**

## The site
The catalog site (`docs/index.html`, published on GitHub Pages) is a single
static page. It has:

- no analytics, trackers, or third-party scripts;
- no forms, accounts, or sign-ups;
- no cookies and no browser storage (`localStorage`/`sessionStorage`).

Its only network fetch is the catalog data itself
(`data/index.json` from this repository). Search and filters run locally in
the page. Outbound links go to GitHub and to the Reddit communities listed
in entries; following them is the reader's choice and those sites have
their own policies. GitHub Pages hosting itself may log standard web-server
request data under GitHub's policies — that is outside this repository's
control and nothing in this repo reads it.

## The skills
Skills in `skills/` are instructions for an AI agent running on the
reader's own machine/session. The ones that touch reader input are gated
by these rules, stated in each skill:

- `profile-interview`: the profile stays with the user (conversation, or a
  local file they ask for). It is never transmitted, committed, or
  published, and the skill asks only questions that change a filter — no
  names, emails, addresses, accounts, or credentials. It never looks the
  user up or fetches personal data about them.
- `market-entry`: reads catalog data and the user's own profile only. No
  contact lists, no scraping people, no outreach, no sign-ups or paid
  credits to fill gaps.
- `add-business` / `add-region`: free public pages read by hand; no
  sign-ups, accounts, API keys, bulk scraping, or contacting people; no
  personal data (operator contacts, emails, phone numbers) written into
  catalog rows.

## The catalog data
Entries are neutral, sourced facts about business niches. The only named
individuals are people named in cited public sources as buyer evidence
(who decided on or paid for software), recorded with role, year, and source
link. There are no operator contact lists, and adding one is out of scope
by design.

## Repository automation
The only workflow (`validate`) runs on pull requests and pushes to `main`
with read-only permissions (`contents: read`). It installs two Python
packages (`pyyaml`, `jsonschema`, unpinned in `requirements.txt`) and runs
the validator and index check. GitHub Actions are referenced by major
version tag (`actions/checkout@v4`, `actions/setup-python@v5`), not pinned
to commit SHAs — a known, accepted trade-off for a read-only validation
job, recorded here rather than hidden.

## Reporting
Found a figure that exposes personal data, a dead or wrong source, or a
security issue in the site/skills? Open an issue using the templates
(blank issues are disabled so reports carry the needed detail), or a pull
request with the fix.
