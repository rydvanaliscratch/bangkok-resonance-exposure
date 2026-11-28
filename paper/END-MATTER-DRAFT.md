# End matter (27 Nov 2026). APPROVED by Rydvanali 27 Nov (E2 option a; author-year citations; M1-M4 and R-a applied). Hamza to confirm his title-page details, contributions and AI lines.

Drafted by Claude at Rydvanali's request (27 Nov) from DECISIONS.md, PREREG-CHANGES.md, AI-USE-LOG.md and the sources
themselves. Because Claude drafted these items (not language-edited an author draft), the AI statement and Methods 2.10
say so (changes M1-M3 below). Every reference was checked on 27 Nov against the publisher, Crossref/DataCite or the PDF.

---------------------------------------------------------------------------------------------------------------------
## E1. Title page

**Testing standard height-to-period formulas against measured tall buildings in Bangkok, and mapping where building and
site periods match**

Rydvanali Yessimkhan (1, *) and Syed Muhammad Hamza Sohaib (2)
(1) Chindamanee School, 41 Soi 18, Bang Mot, Chom Thong, Bangkok 10150, Thailand
* Corresponding author: rydvanaliscratch@gmail.com; ORCID: https://orcid.org/0009-0009-7392-0733
(2) Future World Roots Schools and Colleges, Precinct 1, Bahria Town, Karachi 75340, Pakistan. hamza68sohaib@gmail.com

Preprint, not peer reviewed. Version 1, [TBC: posting date] 2026.

---------------------------------------------------------------------------------------------------------------------
## E2. Acknowledgements

Decided 26 Nov: no acknowledgement of the two professors in version 1 (asked in the emails; added in version 2 if they
agree). JHSS requires any supervisor or mentor to be named here. Options for version 1:
- (a) **No Acknowledgements heading in version 1** (AI use is in Section 2.10 and the AI statement). [recommended]
- (b) One line: "No supervisor or mentor was involved in this work." [only if true: Captain to confirm no teacher helped]

---------------------------------------------------------------------------------------------------------------------
## E3. Author contributions (CRediT roles)

**R.Y.:** Conceptualisation (chose the study and set the research question); Methodology (set the hypotheses, the pass
marks and the pre-registration; made every decision recorded in the decision log); Validation (hand checks of the
digitised Fig. 5 values and of the Subedi et al. (2021) station values; re-derivation of all 13 equations); Investigation
(obtained the 2026 measurement paper from its author; correspondence with both professors); Formal analysis (ran all
analysis scripts and confirmed their outputs); Writing – original draft (Methods, Results, Discussion 4.1, 4.2 and 4.5,
title, abstract, facts for the figure captions); Writing – review and editing; Project administration.

**S.M.H.S.:** Data curation (downloaded the GHSL heights, the OpenStreetMap buildings and the district boundaries);
Formal analysis (ran scripts 1–3 and check V2); Validation (blind 20-row check of the 2013 site table; reference check);
Investigation (literature look-ups); Writing – original draft (Introduction; Discussion 4.3, 4.4 and 4.6; Conclusion);
Writing – review and editing.

Changes from the 25 Nov draft: Hamza + "Formal analysis (ran scripts 1–3 and check V2)" (true per AI-USE-LOG "Who did
what"; it was missing) and "Conclusion"; R.Y. + "facts for the figure captions".

---------------------------------------------------------------------------------------------------------------------
## E4. AI statement

The analysis and figure code was written with an AI assistant (Claude, Anthropic) and checked by the authors, who ran
every script, re-derived all 13 equations and ran the automated tests. The scripts that read values from Fig. 5 of
Poovarodom et al. (2026) and from the 2013 site tables were also written with the AI assistant and checked by hand
(Sections 2.5 and 2.7). The AI assistant also helped find sources, drafted options for decisions (every decision was the
authors'), reviewed the project, language-edited and fact-checked the sections the authors wrote first (every change
was listed and approved), joined the authors' facts into the figure captions, and compiled the table of changes
(Table 1), the data and code availability statement and the reference list from the project records, which the authors
checked. One author (S.M.H.S.) used Gemini (Google) for help installing the software and for wording help on one
decision-log entry and on Discussion Sections 4.3, 4.4 and 4.6. The authors wrote the Introduction, Methods, Results,
Discussion and Conclusion themselves, and all interpretation is theirs. The full record is AI-USE-LOG.md in the
repository.

### Matching fixes needed in Methods 2.10 (its AI paragraph is now not fully true)
| # | Now | Proposed | Why |
|---|---|---|---|
| M1 | "for the wording of one decision-log entry; it was not used for the analysis or the paper." | "for the wording of one decision-log entry and for wording help on Discussion Sections 4.3, 4.4 and 4.6; it was not used for the analysis." | Hamza used Gemini for Discussion wording (27 Nov) |
| M2 | "and language editing and fact-checking of drafts the authors wrote first." | "language editing and fact-checking of drafts the authors wrote first, joining the authors' facts into figure captions, and compiling the table of changes, the data availability statement and the reference list." | AI-USE-LOG 25 Nov (captions) and 27 Nov (end matter) |
| M3 | "the text was drafted by the authors" | "the sections were drafted by the authors" | captions and end matter were not drafted by the authors |
| M4 | "The analysis code" | "The analysis and figure code" | scripts/07_figures.py is Claude's |

---------------------------------------------------------------------------------------------------------------------
## E5. Data and code availability

The code, the pre-registration (git tag v0.1-prereg, 13 October 2026), the decision log, the table of changes, the AI-use
log and all summary results are available at https://github.com/rydvanaliscratch/bangkok-resonance-exposure and archived
on Zenodo (https://doi.org/10.5281/zenodo.24629061). Input data: building heights from GHS-BUILT-H R2023A (Pesaresi & Politis, 2023;
tile R8_C28, downloaded 30 October 2026; open, reuse with attribution); building heights from OpenStreetMap (OpenStreetMap
contributors, 2026; downloaded 30 October 2026 via the Overpass API; ODbL); Bangkok district boundaries from the
Humanitarian Data Exchange (Royal Thai Survey Department & OCHA, n.d.; downloaded 17 November 2026; CC BY-IGO); site
periods from the TSRI report of Poovarodom et al. (2013; free PDF) and from Subedi et al. (2021). The building periods
read from Fig. 5 of Poovarodom et al. (2026) are not shared, because that paper is under copyright; the reading script is
in the repository, so the values can be re-created from the published figure.

Note for authors: "AI-use log" added to the list (it is in the repo and the AI statement points to it).

---------------------------------------------------------------------------------------------------------------------
## E6. Table 1. Changes made after pre-registration (13 October 2026)

Full text and reasons: DECISIONS.md and PREREG-CHANGES.md (same dates). No hypothesis, threshold, pass mark, primary
formula or matching window was changed. Two notes about obtaining the 2026 paper (21 and 23 October) are omitted here.

| # | Date (2026) | Kind | Change | When it was decided |
|---|---|---|---|---|
| 1 | 27 Oct | Correction | The pre-registration names the formula's source as "Yodsudjai et al. (2025)"; the correct source is Ornthammarath et al. (2025a) | On reading the source |
| 2 | 27 Oct | Rule interpreted | V1 verdict uses only buildings of 150 m or more (the formula was fitted on 7–142 m); 142–150 m excluded as ambiguous; all readable buildings reported as a secondary result that may include fitting buildings | Before any value was read from Fig. 5 |
| 3 | 27 Oct – 9 Nov | Gap filled | How Fig. 5 values are read: fixed rules, a script with two blind 20-marker checks by an author, a positive control (slope within 3% of the paper's 0.0202), and one test per building using its longer period | Before any value was read |
| 4 | 10 Nov | Rule interpreted | Four markers on one line at 205 m read as two buildings; all three pairings computed; V1 stated as pass or fail only if all agree | Before the authors saw V1 (the AI assistant had seen it while testing code; disclosed) |
| 5 | 10 Nov | Gap filled | Primary site period = the ~1 s peak (Bangkok also has peaks near 3 and 6 s) | Before any site value was entered or any map was run |
| 5b | 10 Nov | Gap filled | For H1, each cell is assigned to the district that contains its centre | Coded before H1 was run (17 Nov) |
| 6 | 10 Nov | Added (exploratory) | Second map with the ~6 s deep-basin period (4.0–7.6 s) | Before it was computed; not used for H1–H3 |
| 7 | 10 Nov | Added (exploratory) | Building-level check with OpenStreetMap heights | Before it was computed; not used for H1–H3 |
| 8 | 10 Nov | Added (exploratory) | Building periods × 1.30 to represent strong shaking (building-level check only) | Before it was computed; not used for H1–H3 |
| 9 | 15 Nov | Gap filled | Site-period layer built from 126 sites of Poovarodom et al. (2013) instead of 5 sites of Subedi et al. (2021); the 5 Subedi sites became the independent check V3 | Before the main map was run |
| 10 | 25 Nov | Added (sensitivity) | "Site layer raised": every site period × 1.179 (mean station/layer ratio from V3) | Before it was computed; not used for H1–H3 |

Check for authors: the 13 Nov relabel of the 47-building result was withdrawn on 27 Nov before posting
(fix 1), so it is not in Table 1 (it never reached the posted paper). It stays in PREREG-CHANGES.md row 17.

---------------------------------------------------------------------------------------------------------------------
## E7. References (APA 7; author–year, alphabetical; every entry checked 27 Nov 2026)

American Society of Civil Engineers. (2021). *Minimum design loads and associated criteria for buildings and other structures* (ASCE/SEI 7-22). https://doi.org/10.1061/9780784415788
Gangone, G., Gallipoli, M. R., Tragni, N., Vignola, L., & Caputo, R. (2023). Soil-building resonance effect in the urban area of Villa d'Agri (Southern Italy). *Bulletin of Earthquake Engineering, 21*(7), 3273–3296. https://doi.org/10.1007/s10518-023-01644-8
Keçeli, A., & Cevher, M. (2018). Zemin hakim periyodu ve bina yüksekliği rezonans ilişkisi [Soil dominant period and resonance relation of building height]. *Uygulamalı Yerbilimleri Dergisi, 17*(2), 203–224. https://doi.org/10.30706/uybd.463982
Khaosod English. (2025, March 31). Probe focuses Thai-Chinese venture in Bangkok's fatal building collapse. https://www.khaosodenglish.com/featured/2025/03/31/probe-focuses-thai-chinese-venture-in-bangkoks-fatal-building-collapse/
Miranda, C., Stolte, A., Bhatta, J., Baird, A., Hogan, L., Bothara, J., & Sim, C. (2025). *Preliminary reflections from the New Zealand Learning from Earthquakes delegation* [Extended abstract]. TSER2025, Bangkok, Thailand. https://earth.nrct.go.th/EarthLib/dashboard/uploads/documents/tser2025_36_690b8164885f6_1762361700.pdf
Nation Thailand. (2025, December 27). Probe finds substandard concrete and illegal design in State Audit Office building collapse; 23 indicted. https://www.nationthailand.com/news/general/40060405
OpenStreetMap contributors. (2026). *OpenStreetMap* [Data set; buildings with height or floor count, retrieved 30 October 2026 via the Overpass API]. https://www.openstreetmap.org
Ornthammarath, T., Jirasakjamroonsri, A., Pornsopin, P., Rupakhety, R., Poovarodom, N., Warnitchai, P., & Toe, T. T. T. (2023). Preliminary analysis of amplified ground motion in Bangkok basin using HVSR curves from recent moderate to large earthquakes. *Geoenvironmental Disasters, 10*, Article 28. https://doi.org/10.1186/s40677-023-00259-0
Ornthammarath, T., Tha Toe, T. T., Rupakhety, R., Malaga-Chuquitaype, C., Ranaweera, J., & Pradittan, P. (2025a). Empirical formulas and artificial neural networks to estimate the fundamental periods of existing and instrumented RC buildings in Thailand. *Journal of Building Engineering, 100*, Article 111691. https://doi.org/10.1016/j.jobe.2024.111691
Ornthammarath, T., Warnitchai, P., Maruyama, Y., Pornsopin, P., & Yamazaki, F. (2025b). Far-field ground motion characteristics of the Bangkok Basin, Thailand, in the 2025 Mw 7.7 Mandalay earthquake: Initial insights. *Bulletin of Earthquake Engineering, 23*(15), 6577–6602. https://doi.org/10.1007/s10518-025-02295-7
Pananont, P., Pholsonda, P., Pornsopin, P., Furlong, K., Hayashi, K., Muangnoi, S., & Prasertwongphilai, K. (2026). Observed H/V responses across Thailand from the 2025 Mw 7.7 Myanmar earthquake: Implications for geologically controlled seismic hazard. *Seismological Research Letters, 97*(3), 1681–1696. https://doi.org/10.1785/0220250388
Pesaresi, M., & Politis, P. (2023). *GHS-BUILT-H R2023A – GHS building height, derived from AW3D30, SRTM30, and Sentinel2 composite (2018)* [Data set]. European Commission, Joint Research Centre. https://doi.org/10.2905/85005901-3A49-48DD-9D19-6261354F56FE
Poovarodom, N., Chanpheng, T., & Warnitchai, P. (2013). *Seismic microzonation by investigation of local site characteristics* (Research report RDG5330026). Thailand Science Research and Innovation (TSRI). https://elibrary.tsri.or.th/fullP/RDG5330026/RDG5330026_full.pdf
Poovarodom, N., Ko, K. T. Z., Likhitsuwan, P., Jirasakjamroonsri, A., & Warnitchai, P. (2026). Dynamic characteristics of tall buildings in Bangkok associated with the 28 March 2025 Mw 7.7 teleseismic earthquake. *Journal of Earthquake Engineering, 30*(16), 3615–3636. https://doi.org/10.1080/13632469.2026.2676969
Poovarodom, N., Warnitchai, P., Petcharoen, C., Yinghan, P., & Jantasod, M. (2004). Dynamic characteristics of non-seismically designed reinforced concrete buildings with soft soil condition in Bangkok. In *Proceedings of the 13th World Conference on Earthquake Engineering* (Paper No. 1264). Vancouver, Canada. https://wcee.nicee.org/wcee/article/13_1264.pdf
Pornsopin, P., Chaila, S., Promsuk, C., Kamjudpai, C., Pananont, P., Phetkongsakul, K., Rungjaeng, W., & Boonchu, N. (2024). Seismic hazard microzonation map for the central plain of Thailand. *Progress in Applied Science and Technology, 14*(1), 42–53. https://doi.org/10.60101/past.2024.251551
Royal Thai Survey Department & OCHA. (n.d.). *Thailand – Subnational administrative boundaries* [Data set; file tha_admin_boundaries.shp.zip, retrieved 17 November 2026]. Humanitarian Data Exchange. https://data.humdata.org/dataset/cod-ab-tha
Stolte, A., Miranda, C., Baird, A., Bhatta, J., Bothara, J., Sim, C., & Hogan, L. (2026). *Earthquake reconnaissance in Bangkok, Thailand, following the 28 March 2025 Mandalay earthquake* (Final report, rev. 1.0). Natural Hazards Commission Toka Tū Ake. https://www.naturalhazards.govt.nz/assets/Research/NZ-Delegation-28-Mar-2025-Mandalay-EQ-Report-Final.pdf
Subedi, B., Kiyono, J., Furukawa, A., Ono, Y., Ornthammarath, T., Kitaoka, T., Charatpangoon, B., & Latcharote, P. (2021). Estimation of ground profiles based on microtremor survey in the Bangkok Basin. *Frontiers in Built Environment, 7*, Article 651902. https://doi.org/10.3389/fbuil.2021.651902
U.S. Geological Survey. (2025). *M 7.7 – 2025 Mandalay, Burma (Myanmar) earthquake* [Event page]. https://earthquake.usgs.gov/earthquakes/eventpage/us7000pn9s
Warnitchai, P. (2025). *Understanding earthquake risk in Thailand: Reflections on the 28 March 2025 event* [Extended abstract]. TSER2025, Bangkok, Thailand. https://earth.nrct.go.th/EarthLib/dashboard/uploads/documents/tser2025_13_690b816467fd2_1762361700.pdf
Yamanaka, H., Wenzel, A. M., Tsuno, S., Matsuoka, M., Kishiki, S., Hirano, I., Kosaka, H., Maruyama, Y., Shoji, G., Poovarodom, N., Likhitsuwan, P., Ornthammarath, T., & Warnitchai, P. (2025). *Earthquake response of high-rise buildings due to long-period ground motions in the Bangkok Metropolitan Area during the 2025 Myanmar earthquake* [Extended abstract]. TSER2025, Bangkok, Thailand. https://earth.nrct.go.th/EarthLib/dashboard/uploads/documents/tser2025_14_690b816469afe_1762361700.pdf

### Reference notes (what the check found)
- R-a ASCE 7-22: its DOI record gives 2021, but the paper's text cites "ASCE, 2022" (2 places). Fix: change both to "(ASCE, 2021)" so text and list agree. [needs approval]
- R-b Keçeli & Cevher (2018): Crossref lists Cevher first, but the publisher's page prints Keçeli first, so the citation is right.
- R-c Ornthammarath 2023 and 2025a: Crossref spells the same co-author two ways ("Toe, Tun Tun Tha" / "Tha Toe, Tun Tun"); kept as each publisher records it.
- R-d Poovarodom et al. (2013): the Thai cover says 2555 (= 2012 CE); the project ran August 2010 – April 2013. "2013" kept.
- R-e Dropped (not cited anywhere): Poovarodom & Jirasakjamroonsri (2016), Tuladhar et al. (2004), Clopper & Pearson (1934), Efron (1979).
- R-f OpenStreetMap, the HDX boundaries and GHSL are cited only in Data and code availability (and GHSL in Methods).
- R-g JHSS asks for numbered citations (1), (2–5); this list is author–year for the preprint (decision D-cite).
