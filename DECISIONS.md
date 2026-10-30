# Decision log

Every judgement call, newest at the bottom. Date, who, what, why. Never delete an entry. If a decision is
reversed, add a new entry saying so.

| Date | Who | Decision | Why |
|---|---|---|---|
| 2026-09-25 | Rydvanali | Two-person project, 6 weeks. Video-derived periods dropped | Measured tall-building periods exist in the literature for V1, so video is not needed |
| 2026-09-25 | Rydvanali | Analysis code written by Claude; team supplies inputs, runs, checks, writes all prose | Standing project rule; logged in AI-USE-LOG.md |
| 2026-09-25 | Claude (proposed) | GHSL **ANBH** (net) rather than AGBH (gross) | Net height averages over built surfaces only, so it dilutes towers less. Confirm |
| 2026-09-25 | Claude (proposed) | Exposure counted in cells, not built-up area | GHSL built-surface layer not used, to keep scope small. Stated as a limitation. Confirm |
| 2026-10-10 | Rydvanali (Claude found) | H3 code fixed before freeze: denominator = cells exposed under either formula, as the pre-registration text says | Code divided by all built cells; would have failed H3 because of a bug. Logged in AI-USE-LOG.md |
| 2026-10-12 | Rydvanali | Thresholds confirmed: H1 < 10 of 50 districts; H2 ≥ 60%; H3 ≥ 10%; V1 ≥ 2/3 within ±25% | Decided before any real data opened |
| 2026-10-12 | Rydvanali | H2 wording clarified: storeys = cell's average net building height ÷ 3.2 m | Cell heights are averages, not single buildings |
| 2026-10-12 | Rydvanali | 100-cell rule: < 100 exposed cells → H1–H3 descriptive only | Hypothesis tests on tiny counts are meaningless |
| 2026-10-12 | Rydvanali | Added (reporting only, pass marks unchanged): uniform-site-period baseline; 95% Clopper–Pearson interval on V1; 95% bootstrap intervals on V2 | Answers what JHSS reviewers asked most often (JHSS-DESIGN-NOTES.md) |
| 2026-10-13 | Rydvanali | V1 verdict uses ambient (pre-earthquake) periods only; during/after periods reported, not tested. Added `condition` column. Fallback: Poovarodom et al. (2004) 50 buildings only if not in the Yodsudjai fitting set | 2026 paper reports up to 40% period elongation in the quake; the formula describes ambient periods. Decided before any measured period was seen |
| 2026-10-13 | Rydvanali | 2026 JEE paper: lead author is N. Poovarodom; asked him for an author copy (P.S. in same thread). No free copy found online. Buy single-article access if no copy by Wed 14 Oct evening | Kill gate V1 depends on it |
| 2026-10-13 | Hamza | Confirmed the pre-registration rules sent on 13 Oct (H1–H3 thresholds, 100-cell rule, V1 pass mark, three additions). GitHub: ham2zaa. Miniforge and Git installed | Reply to the setup message, Discord |
| 2026-10-13 | Hamza | Confirmed the V1 rule (verdict on ambient pre-earthquake periods only; during/after reported) | Discord, before sealing |
| | | GHSL tile name + download date: | |
| | | Study-area bounding box confirmed against district file: | |
| | | Site-period source and digitising method: | |
| | | ASCE 7 edition and Table 12.8-2 values checked: | |

| 2026-10-30 | Hamza | GHSL tile R8_C28 downloaded | Required for scripts 1–3 building height processing |