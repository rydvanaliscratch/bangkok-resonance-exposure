"""Assemble the preprint (one PDF + a separate captions file) from the approved paper/*.md files.
Text is copied, never rewritten: only headings are cleaned, HTML equations turned into LaTeX,
and draft-only notes left out. Run from the repo root:  python paper/build_preprint.py
"""
import re, subprocess, pathlib, datetime
P = pathlib.Path("paper"); OUT = P / "build"; OUT.mkdir(exist_ok=True)
read = lambda f: re.sub(r"<!--.*?-->", "", (P / f).read_text(), flags=re.S)

EQ = {  # the six numbered equations, exactly as in Methods 2.4 and 2.6
 "T = 0.019 H": r"T = 0.019\,H \tag{1}",
 "T = 0.069 N, with N = H / 3.2 m the number of storeys": r"T = 0.069\,N, \quad N = H / 3.2\ \mathrm{m} \ \text{(number of storeys)} \tag{2}",
 "T = 0.0488 H<sup>0.75</sup>": r"T = 0.0488\,H^{0.75} \tag{3}",
 "T = 0.0466 H<sup>0.9</sup>": r"T = 0.0466\,H^{0.9} \tag{4}",
 "R = T<sub>building</sub> / T<sub>site</sub>": r"R = T_{\mathrm{building}} / T_{\mathrm{site}} \tag{5}",
 "0.80 ≤ R ≤ 1.25": r"0.80 \le R \le 1.25 \tag{6}",
}
def body(f, new_h1):
    t = read(f).split("\n")
    assert t[0].startswith("# "); t[0] = "# " + new_h1
    out = []
    for line in t:
        if line.startswith("&nbsp;"):
            s = re.sub(r"(&nbsp;)+", " ", line).strip()
            s = re.sub(r"\s*\(\d\)$", "", s).strip()
            assert s in EQ, s
            line = "$$" + EQ[s] + "$$"
        out.append(line)
    s = "\n".join(out)
    assert "<sup>" not in s and "<sub>" not in s and "&nbsp;" not in s and "[TBC" not in s.replace("[TBC: link at release]","").replace("[TBC: DOI]",""), f
    return s

fm = read("FRONT-MATTER-AND-CAPTIONS.md")
title = re.search(r"> \*\*(.+?)\*\*", fm).group(1)
abstract = re.search(r"## Abstract[^\n]*\n\n(.+?)\n\n\*\*Changes", fm, re.S).group(1).strip()
keywords = re.search(r"## Keywords[^\n]*\n(.+?)\n", fm).group(1).strip()
caps = re.findall(r"^\*\*Figure (\d)\.\*\* (.+)$", fm, re.M)
assert len(caps) == 7

em = read("END-MATTER-DRAFT.md")
sec = lambda h: em.split("## " + h, 1)[1].split("\n## ", 1)[0]
contrib = [" ".join(par.split("\n")) for par in sec("E3").split("\n\n") if par.startswith("**R.Y.") or par.startswith("**S.M.H.S.")]
assert len(contrib) == 2 and all(len(c) > 300 for c in contrib), contrib
ai = sec("E4").split("\n\n")[1].split("\n###")[0].strip()
avail = sec("E5").split("\n\n")[1].strip()
table = [l for l in sec("E6").split("\n") if l.startswith("|")]
table[1] = "|--|-------|-------------|-------------------------------------------|--------------------|"
table_intro = sec("E6").split("\n\n")[1].strip()
linkify = lambda s: re.sub(r"(?<!<)(https?://[^\s)\]]+?)([.,;]?)(?=\s|\)|$)", r"<\1>\2", s)
refs = [l for l in sec("E7").split("### Reference notes")[0].split("\n")[1:] if l.strip()]
assert len(refs) == 22, len(refs)
refs = [linkify(r) for r in refs]
avail = linkify(avail)

today = datetime.date.today().strftime("%-d %B %Y")
md = f"""---
title: "{title}"
geometry: "left=1in,right=1in,top=0.8in,bottom=0.8in"
fontsize: 12pt
mainfont: "Liberation Serif"
mathfont: "TeX Gyre Termes Math"
linkcolor: blue
urlcolor: blue
---

**Rydvanali Yessimkhan**^1,\\*^ and **Syed Muhammad Hamza Sohaib**^2^

^1^ Chindamanee School, 41 Soi 18, Bang Mot, Chom Thong, Bangkok 10150, Thailand

^2^ Future World Roots Schools and Colleges, Precinct 1, Bahria Town, Karachi 75340, Pakistan; hamza68sohaib@gmail.com

^\\*^ Corresponding author: rydvanaliscratch@gmail.com; ORCID: <https://orcid.org/0009-0009-7392-0733>

Preprint, not peer reviewed. Version 1, {today}.

# Abstract {{-}}

{abstract}

**Keywords:** {keywords}

{body("INTRODUCTION-DRAFT.md", "1. Introduction")}

{body("METHODS-DRAFT.md", "2. Methods")}

{body("RESULTS-DRAFT.md", "3. Results")}

{body("DISCUSSION-DRAFT.md", "4. Discussion")}

# Table 1. Changes made after pre-registration (13 October 2026) {{-}}

{table_intro}

{chr(10).join(table)}

# AI statement {{-}}

{ai}

# Author contributions {{-}}

{(chr(10)*2).join(contrib)}

# Data and code availability {{-}}

{avail}

# References {{-}}

""" + "\n\n".join(r"\hangindent=1.5em\hangafter=1 " + r for r in refs) + "\n\n"
for n, c in caps:
    f = sorted(pathlib.Path("figures").glob(f"fig{n}_*.png"))[0]
    md += f"\\newpage\n\n![]({f}){{width=100%}}\\\n\n**Figure {n}.** {c}\n\n"
(OUT / "preprint.md").write_text(md)
HDR = r"""\usepackage{setspace}\setstretch{1.15}
\usepackage{xurl}
\setlength{\parindent}{0pt}\setlength{\parskip}{6pt}
\usepackage{fancyhdr}
\fancypagestyle{plain}{\fancyhf{}\fancyhead[C]{\footnotesize Non-peer-reviewed preprint submitted to EarthArXiv}\fancyfoot[C]{\thepage}\renewcommand{\headrulewidth}{0pt}}
\pagestyle{plain}
"""
(OUT / "header.tex").write_text(HDR)
subprocess.run(["pandoc", str(OUT / "preprint.md"), "-o", str(OUT / "preprint.pdf"), "--pdf-engine=xelatex", "-H", str(OUT / "header.tex")], check=True)
capmd = "# Figure captions\n\n" + "\n\n".join(f"**Figure {n}.** {c}" for n, c in caps) + "\n"
(OUT / "captions.md").write_text(capmd)
subprocess.run(["pandoc", str(OUT / "captions.md"), "-o", str(OUT / "captions.docx")], check=True)
print("built", OUT / "preprint.pdf")
