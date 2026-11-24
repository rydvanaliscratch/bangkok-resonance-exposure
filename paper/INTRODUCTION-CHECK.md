# Introduction check: fact table and proposed fixes (23 Nov 2026)

NOT paper text. Claude's fact-check and grammar check of Hamza's `paper/INTRODUCTION-DRAFT.md` (commit ff3e339), under the
17 Nov writing rule: the authors write the text; Claude fixes only grammar and facts that are wrong or have no source;
the authors approve each change. `INTRODUCTION-DRAFT.md` has NOT been edited. Nothing changes until the authors approve.

Draft length: 859 words. Task B asked for 600-800, so it is about 60 words over. Cutting is the authors' choice.

## Look-ups A1-A3 (Hamza, commit 82b9dbe): checked

| # | Hamza's answer | Claude's check | Verdict |
|---|---|---|---|
| A1 | Pananont et al. (2026), SRL 97(3):1681-1696, about 4-7 s | Publisher page: "Observed H/V Responses Across Thailand from the 2025 Mw 7.7 Myanmar Earthquake: Implications for Geologically Controlled Seismic Hazard", SRL 97(3):1681-1696, doi:10.1785/0220250388. The abstract gives the Bangkok basin's broad, low-frequency amplification as T0 ≈ 4-7 s. Authors (from a paper that cites it): Pananont, Pholsonda, Pornsopin, Furlong, Hayashi, Muangnoi, Prasertwongphilai. | CORRECT. The 4 s comes from the ABSTRACT, so no page number is needed. Methods 2.8 (4.0-7.6 s) stays as it is. |
| A2 | no | Jirasakjamroonsri, Poovarodom & Warnitchai (2018), abstract: ground only, no buildings | CORRECT |
| A3 | no | Ornthammarath et al. (2023): no comparison of building periods with ground periods | CORRECT |
| C | "all OK" | See references R1-R3 below: Stolte et al. 2026 and (if D1 = A) Khaosod English are missing; Nation Thailand (27 Dec 2025) does not state "33-storey" or "Chatuchak". | Small additions needed |

**Do not mix these up:** a DIFFERENT Pananont paper exists: Pananont et al. (2025), SRL 96(6):3409-3420, doi:10.1785/0220250142
(ambient microtremor arrays). It gives 0.8-1.2 s and 2-5 s, not 4-7 s. We cite the 2026 one.

## Errors that came from Claude's own notes (task B "facts" column, written 21 Nov)

Hamza followed the notes correctly. Five of the fact errors below were Claude's, not his. They are:
(1) the 2004 paper's "~400 km earthquake" is about Mexico City 1985, not Bangkok;
(2) the 40% lengthening was measured on 12 re-measured buildings, not 112;
(3) "about 300 m tower, about 6.5 s" is not in the Yamanaka et al. text;
(4) the rooftop-pool spill is in Yamanaka et al., not Warnitchai;
(5) Poovarodom & Jirasakjamroonsri (2016) found high DESIGN spectral accelerations between 0.5 and 4 s. They did not measure "strong amplification".
The lesson is the same as 21 Nov: every fact must be checked against the paper itself, and that includes Claude's notes.

## Sentence table (one question per sentence; facts checked against the source)

Verdict key: ✔ = correct as written · F = a fact fix is needed · G = a grammar fix only · D = the authors must decide.

| S | Question the sentence answers | What Hamza wrote (short) | Checked fact (source) | Verdict |
|---|---|---|---|---|
| **P1** | | | | |
| 1 | What earthquake, when, where? | M7.7, 12:50 local, "along the Sagaing Region", >400 km, "country's deadliest seismic event in over a century" (USGS) | USGS: M7.7, 06:20:52 UTC = 12:50:52 Myanmar time (13:20 in Bangkok), 10 km deep, near Mandalay, on the Sagaing **Fault**. A USGS paper gives 475 km of rupture, so ">400 km" is true. "Deadliest in over a century" has NO source. Sources say "most powerful since 1912"; Wikipedia ranks the 1930 Bago earthquake as possibly deadlier. | F + G (D4) |
| 2 | How far from Bangkok? | ~1,000 km NW; "felt in the city" | Warnitchai (2025): "about 1000 km from the earthquake epicenter". ✔ | G |
| 3 | What happened to tall buildings? | High-rises swayed; rooftop pools spilled (Warnitchai; Yamanaka) | Yamanaka et al. p.1: water overflowed from rooftop pools ✔. Warnitchai: high-rises "strongly shaken by the resonance effect" (no pools). Both citations can stay because the sentence makes both claims. | G |
| 4 | What collapsed? | "Following this event", uncompleted 33-storey SAO building, Chatuchak (Nation Thailand) | The collapse happened DURING the shaking, not after. Nation Thailand 27 Dec 2025 does NOT say 33-storey or Chatuchak, and other Nation Thailand reports say "30-storey". Khaosod English (31 Mar 2025) says 33-storey, 137 m, Chatuchak, and the only building in Bangkok to collapse. | F (D1) |
| 5 | Can our study explain it? | Probe: design flaws, improper steel reinforcement, substandard concrete; "our study does not attempt to explain" | Nation Thailand 27 Dec 2025: concrete below the required strength, design not compliant with the law, rebar anchorage too short; 23 indicted ✔. Collapse rule is kept ✔. The full stop is missing. | G |
| **P2** | | | | |
| 6 | What is under Bangkok? | Basin ~800 m deep, capped by soft clay (Warnitchai; Ornthammarath 2023) | Warnitchai: "800 m deep soil basin" ✔. Ornthammarath 2023: basement about 600-850 m deep in central Bangkok, with a soft clay layer on top ✔ | ✔ |
| 7 | What does it do to shaking? | "traps seismic waves and amplifies" long-period shaking | Amplification ✔ (Warnitchai; Ornthammarath 2023: about 3 times, caused by local surface waves). Neither source says "traps". | F |
| 8 | Which bands were amplified on 28 Mar 2025? | 1-3 s and 5-7 s; "disproportionately affected taller structures" | Ornthammarath et al. 2025b, Sec. 5: 1-3 s and 5-7 s ✔. The paper stresses long-period structures ✔ | ✔ |
| 9 | What is resonance? | Periods align, so sway is much stronger, "creating a serious structural hazard" | The swing idea needs no citation. "Serious structural hazard" is a new claim with no source, and it sits close to the collapse rule. | D6 |
| **P3** | | | | |
| 10 | Has the ground been measured? | Microtremors; two surveys of ~149 sites each; 126 clear sites from 2013 used | Poovarodom et al. 2013 report: 149 sites, 126 with a clear period ✔. Pornsopin et al. 2024: "149 microtremor measurement sites", central plain ✔ | G (long) |
| 11 | What short ground period? | ~1 s (our map); 0.68-0.86 s at 5 sites; "strong amplification" 0.5-4 s at 20 sites | Subedi et al. 2021: 5 sites, 0.68-0.86 s ✔. Poovarodom & Jirasakjamroonsri 2016: 20 sites, design response spectral accelerations "generally high" between 0.5 and 4 s. That is a design-shaking result, not a measured amplification. The citations are in the opposite order to the facts. | F + G |
| 12 | What slow (deep-basin) period? | 4.5-7.6 s at ten tall-building sites, "later refined to 6.7-7.8 s"; 2-5 s elsewhere (Miranda; Pornsopin) | Miranda et al. 2025: 4.5-7.6 s, preliminary, ten building sites ✔. **6.7-7.8 s comes from a different source: Stolte et al. (2026) final report, Sec. 5, p. 34. It is not cited.** Pornsopin et al. 2024 Sec. 3.1: Bangkok and Pathum Thani 0.2-0.5 Hz, which is 2-5 s ✔. "remain inconsistent when considering their range, ranging" is unclear wording. | F + G |
| 13 | How is a building's period estimated? | 74 buildings, 7-142 m, T = 0.019H; "**unlike the standard US code formulas** … sway slightly slower partly due to soft soil" | Ornthammarath et al. 2025a (PDF): 74 Bangkok buildings, 7-142 m, T1 = 0.019H ✔. The paper's comparison is with "published literatures", not the US code: soil-structure interaction makes Bangkok periods longer ✔. **Against the US code the claim is wrong in part:** the ASCE concrete-frame formula gives LONGER periods than 0.019H for tall buildings (our V1: median +20% to +43%). | F |
| 14 | Do towers sway like that in a real earthquake? | Videos: most towers "roughly 30% slower"; "a 300 m tower taking 6.5 s"; "post-earthquake checks of **112** buildings", up to 40% slower | Yamanaka et al. p.2: MOST video periods are longer than the equation, and their regression is about 30% larger ✔ (an average, not every tower). **"300 m, 6.5 s" is not in the text** (the text gives heights of 87-315 m and one tower averaging 6.9 s, height not given). Poovarodom et al. 2026 (PDF, Sec. 5): **12** buildings (50-214 m) were re-measured after the quake, out of the 112 measured before it. Abstract: "several structures … permanent period elongation of up to 40%" ✔ | F (D2) |
| **P4** | | | | |
| 15 | Did anyone warn before? | 2004: 15-25 storeys near ~1 s ✔; "soil reacted strongly even to an earthquake roughly **400 km** away" | Poovarodom et al. 2004: 15-25 storeys near the ~1 s soil period ✔ (50 buildings). **The 400 km sentence is about Mexico City (1985), not Bangkok.** For Bangkok the paper mentions 2003 tremors from 850 km (Meiktila, M6.5) and 1,000 km (Sumatra, M5.7). | F (D3) |
| 16 | Resonance maps elsewhere? | Villa d'Agri: 239 points, periods from height, mapped against soil; "an approach we scale up" | Gangone et al. 2023: 239 measurements (154 ground, 85 buildings), periods from height, overlap of frequency ranges ✔. The citation sits after OUR claim and should go after THEIR facts. | G |
| 17 | Is there an agreed "close enough" rule? | "there isn't a single universal rule or law" | ✔ (the citations in S18 support it). "isn't" is a contraction (shortened form) and should not be used in a paper. | G |
| 18 | What rules are used? | "Some define" 0.5-1.5×; Italian study: overlap of "uncertainty ranges" | Keçeli & Cevher 2018: 0.5-1.5× ✔ (ONE study, so not "Some"). Gangone: overlap of the FREQUENCY ranges ✔ | G |
| 19 | What is missing? | "Thus, despite these foundations, to our knowledge, no city wide map…" | ✔ It says "to our knowledge" and never "first". "Thus" is the wrong linking word (the sentence contrasts, it doesn't conclude). "city wide" should be "city-wide". | G |
| **P5** | | | | |
| 20 | Our question? | Quoted question | Identical to Methods 2.1 ✔ | ✔ |
| 21 | How did we avoid fooling ourselves? | Pre-registration before opening "any real conducted data"; "output bias" | Methods 2.1: frozen before any real data file was opened (tag v0.1-prereg, 13 Oct 2026) ✔. 3 hypotheses + 3 checks ✔ | G |
| 22 | Step 1? | Formula vs measured tall buildings | ✔ | ✔ |
| 23 | Step 2? | "…which were mapped where … match across 50 distrcits" | The map covers the whole study box (886 of the 999 exposed cells are inside Bangkok), and districts are where we COUNT. The sentence is garbled and has a typo. | G |
| 24 | Step 3? | Single buildings show the towers "the **district grid** cannot resolve" | It is the **100 m map cells** that hide single towers: the satellite averages each 100 m square (V2: a 158 m OSM cell read as 42.7 m). This step was **added after pre-registration** (Methods 2.8), and the previous sentence says what was pre-registered. | F (D5) |
| 25 | What will the reader find? | "indicates and showcases … reveals" | ✔ No numbers ✔. Wordy. | G |

## Proposed changes (each needs the authors' yes / no)

G = grammar · F = fact · C = citation. Deleted text in ~~strikethrough~~, added text in **bold**.

| # | S | Type | Change | Why |
|---|---|---|---|---|
| 1 | 1 | G | "a shallow magnitude ~~of~~ 7.7 earthquake" | grammar |
| 2 | 1 | F | "struck ~~along the Sagaing Region~~ **on the Sagaing Fault** near Mandalay" | it is a fault; the epicentre is in Sagaing Region |
| 3 | 1 | F | "rupturing over 400 km of the ~~region~~ **fault**" | the fault ruptured, not the region |
| 4 | 1 | F/D4 | delete ", marking it the country's deadliest seismic event in over a century" | no source; possibly wrong |
| 5 | 1 | G | "12:50 local **(Myanmar)** time" | 12:50 in Myanmar = 13:20 in Bangkok; a Thai reader may be confused |
| 6 | 2 | G | "Although~~,~~ the epicentre was roughly 1,000 ~~Kilometers~~ **km** northwest of Bangkok, ~~that particular~~ **the** earthquake was felt in the city" | comma, units |
| 7 | 3 | G | "~~This resulted in many High-rise buildings across Bangkok to experience swaying~~ **As a result, many high-rise buildings across Bangkok swayed** during the shaking, causing water…" | grammar, capital H |
| 8 | 4 | F/D1 | "~~Following this event~~ **During the earthquake**, an uncompleted 33-~~S~~**s**torey building… collapsed **(Khaosod English, 2025)**" | it collapsed during the shaking; Nation Thailand Dec 2025 has no storey count or district |
| 9 | 5 | G | "…stemmed from design flaws, improper**ly anchored** steel reinforcement and substandard concrete **(Nation Thailand, 2025). Our** ~~meaning our~~ study **therefore** does not attempt to explain this specific structural failure**.**" | the source says the anchorage was too short; the cite goes with the finding; missing full stop |
| 10 | 7 | F | "This underground geology ~~traps seismic waves and~~ amplifies slow…" | "traps" is not in either source |
| 11 | 9 | D6 | delete "and creating a serious structural hazard" | unsourced; keeps us far from the collapse claim |
| 12 | 10 | G | "…central plain**;** ~~with~~ 126 **sites with a clear period** ~~clear-period sites~~ from the 2013 survey **form** ~~forming~~ the basis…" | sentence too long |
| 13 | 11 | F/G | "…produces ~~quick~~ **short** periods of around 1 s**, which** our primary map ~~relies on with~~ **uses. E**arlier studies record**ed** 0.68–0.86 s at five ~~locations~~ **sites (Subedi et al., 2021)** and ~~strong amplification~~ **high design spectral accelerations** between 0.5 and 4 s ~~across~~ **at** 20 sites (Poovarodom & Jirasakjamroonsri, 2016~~; Subedi et al., 2021~~)." | the 2016 result is design shaking; each cite goes with its fact |
| 14 | 12 | G | "…much slower periods that ~~remain inconsistent when considering their range~~ **are not yet known precisely**, ranging…" | unclear wording |
| 15 | 12 | C | "(later refined to 6.7–7.8 s**; Stolte et al., 2026**)" | a different source from Miranda et al. 2025 |
| 16 | 13 | F | "~~When considering the structural side as a whole~~ **On the building side**, a building's natural period is estimated from its height~~; unlike the standard US code formulas,~~**:** measurements of 74 **Bangkok** ~~local~~ buildings (7–142 m tall) give ~~(~~T = 0.019H~~)~~**, which differs from the US code formulas (ASCE, 2022), and show** ~~coming to the conclusion~~ that Bangkok's buildings sway slightly ~~slower~~ **more slowly than similar buildings elsewhere,** partly ~~due to~~ **because** the soft soil ~~that~~ lets the foundation move (Ornthammarath et al., 2025a~~; ASCE, 2022~~)." | the paper compares with published buildings, not the US code (one US formula gives longer periods than ours) |
| 17 | 14 | F | "~~During the 2025 earthquake that hit on 28 March, internet videos revealed~~ **Internet videos of the 28 March 2025 earthquake showed** that most towers swayed ~~roughly 30% slower than this exact formula estimation~~ **more slowly than the formula predicts, by about 30% on average**" | 30% is an average fitted through the towers, not each tower |
| 18 | 14 | F/D2 | delete ", with a 300 m tower taking 6.5 s per cycle" | not in the Yamanaka et al. text |
| 19 | 14 | F | "post-earthquake checks of ~~112~~ **12** buildings showing some remained up to 40% slower~~—which~~**. This** shifts tall towers closer to the deep basin's slow period (Yamanaka et al., 2025; Poovarodom et al., 2026)." | 12 were re-measured after the quake; 112 is the survey before it |
| 20 | 15 | F/D3 | "…~~1 s period~~ **period of about 1 s** ~~and that the city's soil reacted strongly even to an earthquake roughly 400 km away~~ (Poovarodom et al., 2004)." + comma: "in Bangkok**,** noting" | the 400 km is Mexico City |
| 21 | 16 | G | "~~Moreover, resonance maps have been applied and made elsewhere, for example,~~ **Resonance maps have also been made elsewhere. For example,** in the Italian town of Villa d'Agri, researchers measured 239 points ~~across~~ **on the** ground and **in** buildings, estimated building periods from height and mapped potential resonance ~~against~~ **with** the underlying soil **(Gangone et al., 2023);** ~~, an approach~~ **our study applies this approach, scaled up** ~~we scale up~~ to an entire megacity using satellite height data~~ (Gangone et al., 2023)~~." | the cite goes after their work, not ours |
| 22 | 17 | G | "~~Across various studies, there isn't a single universal rule or law regarding~~ **There is no single agreed rule for** how close building and ground periods must be to flag resonance." | no contractions |
| 23 | 18 | G | "~~Some define~~ **One study defines** a risk window… whether the ~~uncertainty~~ **frequency** ranges of both ~~periods~~ **the building and the soil** overlapped" | one source; it is frequency ranges |
| 24 | 19 | G | "~~Thus, despite these foundations~~ **However**, to our knowledge, no city-wide map showing where **the periods of** Bangkok's buildings and ground ~~periods~~ align has been published." | linking word, hyphen |
| 25 | 21 | G | "Before we opened any real data ~~and checked any real conducted data~~, we wrote down and froze our three hypotheses and three validation checks as a pre-registration**,** to avoid ~~any output~~ bias **from the results**." | clearer |
| 26 | 23 | G | "Next, we combined satellite building heights with interpolated ground periods ~~which were mapped where buildings and site periods match across 50 distrcits~~ **to map where building and site periods match, and counted the matches in each of Bangkok's 50 districts**." | garbled + typo; the map is wider than the districts |
| 27 | 24 | F/D5 | "~~We then finally~~ **Finally, in an analysis added after the pre-registration,** we examined individual buildings to capture the tall towers that the ~~district grid~~ **100 m map grid** cannot resolve." | the 100 m cells hide towers; label (pre-registration rule) |
| 28 | 25 | G | "The ~~remainder~~ **rest** of this paper ~~indicates and showcases~~ **shows** how well the formula fits Bangkok's tallest towers and ~~reveals~~ where across the city ~~buildings and ground periods~~ **building and ground periods** are in step." | wordy |

## Decisions for the authors (D1-D6)

| # | Question | Options | Recommendation |
|---|---|---|---|
| D1 | Source for "33-storey, Chatuchak" | A: add Khaosod English (31 Mar 2025) for the building and keep Nation Thailand for the probe. B: write "30-storey" (Nation Thailand's April 2025 reports). C: drop the storey count. | **A**: it gives 33 storeys, 137 m and Chatuchak, and is a named newspaper |
| D2 | "300 m tower, 6.5 s" | A: delete. B: Hamza finds the value in a figure of Yamanaka et al. and gives the figure number. | **A**: the text doesn't support it, and the sentence still makes its point |
| D3 | 2004 "400 km" clause | A: delete. B: Hamza rewrites it with what the 2004 paper really says (2003 tremors 850-1,000 km away), after reading p.1 himself. | **A**: simpler; B only if he wants it |
| D4 | "deadliest in over a century" | A: delete. B: keep only with an official source. | **A** |
| D5 | Label step 3 "added after pre-registration" | yes / no | **yes**: our standing rule, and a reviewer would check this |
| D6 | "creating a serious structural hazard" | delete / keep | **delete**: unsourced, and close to the collapse rule |

## References to add to the list (R1-R3)
- R1 (if D1 = A): Khaosod English (31 Mar 2025). Probe focuses Thai-Chinese venture in Bangkok's fatal building collapse. https://www.khaosodenglish.com/featured/2025/03/31/probe-focuses-thai-chinese-venture-in-bangkoks-fatal-building-collapse/
- R2: Stolte, A., Miranda, C., Baird, A., Bhatta, J., Bothara, J., Sim, C., Hogan, L. (2026). Earthquake reconnaissance in Bangkok, Thailand, following the 28 March 2025 Mandalay earthquake. Final report (rev. 1.0, 17 Jun 2026), funded by the Natural Hazards Commission Toka Tū Ake. https://www.naturalhazards.govt.nz/assets/Research/NZ-Delegation-28-Mar-2025-Mandalay-EQ-Report-Final.pdf
- R3: Pananont, P., Pholsonda, P., Pornsopin, P., Furlong, K., Hayashi, K., Muangnoi, S., Prasertwongphilai, K. (2026). Observed H/V responses across Thailand from the 2025 Mw 7.7 Myanmar earthquake: implications for geologically controlled seismic hazard. Seismol. Res. Lett. 97(3):1681-1696. doi:10.1785/0220250388 (cited in Methods 2.8. Second author's initial and full author list to be checked on the publisher page)

## Sources checked for this table
USGS PAGER one-pager us7000pn9s; USGS pubs 70272081 & 70275602 (475 km); Nation Thailand 27 Dec 2025 (40060405) and Apr 2025 reports;
Khaosod English 28 and 31 Mar 2025; Warnitchai (2025) TSER2025; Yamanaka et al. (2025) TSER2025; Ornthammarath et al. (2023) Geoenviron. Disasters;
Ornthammarath et al. (2025a) and Poovarodom et al. (2026), PDFs in data/private/literature; Poovarodom et al. (2013) PDF; Subedi et al. (2021) via
DECISIONS 10 Nov; Poovarodom & Jirasakjamroonsri (2016) abstract; Pornsopin et al. (2024) full text Sec. 3.1; Poovarodom et al. (2004) WCEE PDF;
Gangone et al. (2023) abstract; Keçeli & Cevher (2018) per LITERATURE-CHECK 3b; Stolte et al. (2026) final report; Pananont et al. (2025, 2026) publisher pages;
Jirasakjamroonsri et al. (2018) abstract. Text-only checks: values that appear only in figures could not be checked.


## Applied on 24 Nov 2026 (approved by Rydvanali; Hamza's approval pending)

Rydvanali approved changes 1-28, the decisions D1 = A (Khaosod English), D2-D4 = delete, D5 = yes, D6 = delete, and asked Claude to fix the
three weak spots (paragraph 3 too long, total over 800 words, an abrupt jump at the end of paragraph 2). The extra changes were cuts and
linking words only: no new facts or arguments. Result: 798 words (paragraph 3: 270 -> 241). The original stays in git (commit ff3e339).

| # | S | Type | Change | Why |
|---|---|---|---|---|
| 29 | 14 | C/G | each citation moved next to its own fact; "showing" -> "showed that" | needed once the "300 m" clause was deleted |
| 30 | 6 | cut | "~~The city of~~ Bangkok lies…" | shorter |
| 31 | 9 | link | "**This matters because of resonance, which happens** when…" (was "Resonance happens when…") | joins the 2025 bands to the resonance definition |
| 32 | 11 | cut | "…which our primary map uses**; an earlier study recorded** 0.68–0.86 s at five sites (Subedi et al., 2021)~~ and high design spectral accelerations between 0.5 and 4 s at 20 sites (Poovarodom & Jirasakjamroonsri, 2016)~~." | least relevant fact in the paragraph (design shaking, not a site period). **Poovarodom & Jirasakjamroonsri (2016) is no longer cited in the Introduction or Methods -> remove it from the reference list** |
| 33 | 12 | cut | "~~Deeper beneath the surface of the city itself~~ **Deeper down**, the basin…" | shorter |
| 34 | 13 | link/cut | "~~On the building side, a building's natural period is estimated from its height~~ **Building periods, in turn, are estimated from height**:" | moves from ground to buildings without a list feel |
| 35 | 14 | link/cut | "~~Internet videos of the 28 March 2025 earthquake~~ **However, videos of the 2025 earthquake** showed…" | marks the contrast with the everyday formula |

References now cited in the Introduction that are new: Khaosod English (2025); Stolte et al. (2026). Dropped: Poovarodom & Jirasakjamroonsri (2016).
