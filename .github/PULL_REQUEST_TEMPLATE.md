## What this PR does

- [ ] Adds a new niche
- [ ] Updates an existing niche
- [ ] Adds or updates a region on an existing niche
- [ ] Other (describe)

Niche file(s): `data/niches/<slug>.yaml`

Region key(s): e.g. `US`

## Checklist

- [ ] I searched `data/index.csv` for the niche name and its aliases first; it is not already listed, or I am updating the existing file.
- [ ] Region-specific facts are under the region the sources describe.
- [ ] Every number has a source link in the same file.
- [ ] Quotes are verbatim; paraphrases, old threads, vendor-seeded threads and customer reviews are marked in `flags`.
- [ ] Pain signals list every cited page in `urls`.
- [ ] Each boring check has a result, with a reason for any mild or fail.
- [ ] Neutral fields are filled only from evidence; unknown stays `unknown` or empty.
- [ ] No suitability ratings or personal judgments.
- [ ] If this adds a region: the whole region row is researched, including per-niche `economics` (region currency) and `customer_acquisition`; those blocks are not all `unknown`, and no figure was copied from another region.
- [ ] I ran `python3 scripts/build_index.py` and committed the regenerated index.
- [ ] `python3 scripts/validate.py` passes.
- [ ] Only free public pages, read by hand. No scraping, sign-ups or contacting people.
