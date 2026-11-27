# Changes after pre-registration

The pre-registration (PREREGISTRATION.md, git tag `v0.1-prereg`, 13 Oct 2026) is never edited. Every later change is
listed here, in date order, with its full text and reason in DECISIONS.md (same date). This file is a repository
summary drafted by Claude and checked by the authors; the paper's own version of this table is written by the authors.

**Unchanged since the seal:** hypotheses H1-H3 and their thresholds, the 100-cell rule, the V1 pass mark
(>= 2/3 within +/-25% of T = 0.019H), the primary formula, the resonance window 0.8-1.25, the V2 and V3 criteria.

Kinds of change:
- **Correction**: a factual error fixed.
- **Filling a gap**: something the pre-registration did not specify, fixed before the relevant data were used.
- **Interpreting a sealed rule**: how a sealed rule is applied when the data do not allow it literally.
- **Added (exploratory)**: an extra analysis, labelled as such in the paper, never used for H1-H3 or a gate verdict.

| # | Date | Kind | Change | Why | Could it change a verdict? |
|---|---|---|---|---|---|
| 1 | 21 Oct | Filling a gap (superseded) | Fallback plan if the 2026 paper could not be obtained free: V1 reported as 'not run' | Authors would not pay USD 64 | No; superseded on 23 Oct when the paper arrived |
| 2 | 23 Oct | Note | The pre-registered V1 source (Poovarodom et al. 2026) was obtained; V1 runs as planned | Author copy received | No |
| 3 | 27 Oct | Correction | 'Yodsudjai et al. (2025)' in the pre-registration means Ornthammarath et al. (2025), J. Build. Eng. 100:111691 (same formula, eq. 17; 74 Bangkok buildings, 7-142 m) | Wrong author name found on reading the PDF | No |
| 4 | 27 Oct | Interpreting a sealed rule | V1 verdict set = buildings >= 150 m; 142-150 m excluded as ambiguous; all buildings reported as a secondary result | Sealed rule: V1 is never tested on the formula's fitting buildings; overlap cannot be ruled out below 142 m | Yes: defines which buildings are tested. Fixed before any value was read |
| 5 | 27 Oct | Filling a gap | Fig 5 digitising rules (R1-R11), incl. positive control R8 (slope within 3% of the paper's 0.0202) | The data exist only as a figure | Fixed before reading |
| 6 | 27 Oct | Filling a gap | Digitised values kept private (git-ignored) until the source authors allow sharing | Data from a private author copy | No |
| 7 | 30 Oct | Filling a gap | One V1 test per building, using the longer of its two first-mode periods; every marker reported as secondary | The formula is defined on the longer direction; two markers of one building are not independent | Yes. Fixed before reading |
| 8 | 1 Nov | Filling a gap (amends 5) | Markers read by a script (scripts/digitise_fig5.py) instead of by hand; human overlay check and 20-marker check (seed 20261101, 5 m / 5%) | Reproducible; removes click-by-click reading error | Fixed before any value was read |
| 9 | 2-4 Nov | Applying rule 8 | Script corrected after human checks found false detections (run 1: 3 failures; run 2: 1 failure); final run 3: 82 markers, R8 slope 0.0200 | Rule 8 requires a fix and re-run on any failure | No verdict-set (>= 150 m) marker changed in any run |
| 10 | 4 Nov | Filling a gap | Detections inside solid red masses (8, all < 22 m) kept and flagged 'solid_mass' | Cannot be confirmed by anyone; removing them would be a choice after seeing values | Secondary result only |
| 11 | 9 Nov | Applying rule 8 | No third 20-marker check (no remaining marker moved); the 15 removed detections were checked instead | The check that matches the change | No |
| 12 | 10 Nov | Interpreting a sealed rule | The 205 m chain (4 markers on one line) = 2 buildings; all 3 pairings computed; V1 stated as PASS/FAIL only if all agree; other readings reported | The figure does not show which markers belong together | Yes. Decided before the authors saw V1 (Claude had seen it while testing code; disclosed) |
| 13 | 10 Nov | Filling a gap | Site-period peak: ~1 s (shallow clay) for the primary map and H1-H3; layer from Subedi et al. (2021) points unless better data are found; stated to be nearly uniform | The pre-registration does not name the peak; Bangkok has peaks at about 1, 3 and 6 s | Yes. Decided before any site-period value was entered or any map run |
| 14 | 10 Nov | Added (exploratory) | Second map with the ~6 s deep-basin peak (scenario 4-7.6 s), discussed against the 2025 earthquake | Links the study to the 2025 event | No (not used for H1-H3) |
| 15 | 10 Nov | Added (exploratory) | Building-level check with OpenStreetMap heights against ~1 s and ~6 s | 100 m cell averages reach at most 71 m and cannot resolve towers | No (not used for H1-H3) |
| 16 | 10 Nov | Added (exploratory) | During-earthquake scenario: building periods x 1.30 in the building-level check | Tower periods during the 2025 earthquake were about 30% longer than the formula (Yamanaka et al., TSER2025) | No (not used for H1-H3) |
| 17 | 13-15 Nov | Note (verdict unchanged) | Dr Ornthammarath's answer (dated 27 Oct, noticed 13 Nov, after V1 was run); content withheld until the sender permits it to be shared. V1 verdict kept on the pre-decided >= 150 m set; the all-buildings result relabelled on the basis of the reply (secondary). WITHDRAWN 27 Nov before posting: the answer is a personal communication not yet permitted to be cited, so the all-buildings result keeps its 27 Oct label 'secondary; may include buildings used to fit the formula' (may return in v2 with permission) | Using the author's answer without changing a verdict after seeing it | No: both readings FAIL |
| 18 | 15 Nov | Filling a gap (replaces the data source in 13) | Ground layer from 126 sites of Poovarodom et al. (2013, TSRI RDG5330026) instead of Subedi et al.'s 5; Subedi's 5 become the independent V3 stations | 149 sites across the city instead of 5 (two outside Bangkok); makes V3 possible. Decided before the main map was run | Yes: changes the layer. Fixed before any exposure count existed |

(The ~30% elongation idea from 21 Oct was adopted as row 16.)
