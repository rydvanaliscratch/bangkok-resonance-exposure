# GitHub and DOI: step by step

## A. Set up the repository (week 1, Rydvanali, 20 minutes)

1. Make a GitHub account each if you don't have one. Rydvanali creates a new repository named
   `bangkok-resonance-exposure`. It can start **private**.
2. Settings → Collaborators → add your partner.
3. On your computer, in this folder:
   ```bash
   git init
   git add -A
   git commit -m "Project skeleton"
   git branch -M main
   git remote add origin https://github.com/rydvanaliscratch/bangkok-resonance-exposure.git
   git push -u origin main
   ```
4. Fill in and freeze PREREGISTRATION.md, then:
   ```bash
   git add PREREGISTRATION.md && git commit -m "Freeze pre-registration"
   git tag v0.1-prereg && git push --tags
   ```
   Do this **before** opening any real data. The timestamp is your proof.
5. Open one GitHub **Issue** per task (V1, V2, V3, site-period layer, each figure) and assign it. Close issues
   with the commit that finishes them. The history then shows who did what, which backs up the author list.

## B. What is and isn't committed

| Committed | Not committed (in `.gitignore`) |
|---|---|
| all code, input CSV/GeoJSON files you made, results/, figures/, all .md files | `data/raw/` (GHSL tiles are hundreds of MB; GitHub refuses files > 100 MB). The download script + tile name in DECISIONS.md replace them |
| `data/derived/` small GeoTIFFs (a few MB each) | anything from a paywalled PDF (tables typed from it are fine, with citation; the PDF itself is not) |

## C. Get the DOI (week 6)

1. Make the GitHub repository **public** (Settings → General → Danger Zone → Change visibility).
   Zenodo's GitHub link only archives public repositories.
2. Go to https://zenodo.org → Log in → **Log in with GitHub**.
3. Top-right menu → **GitHub** → find `bangkok-resonance-exposure` → switch it **On**.
4. Check `.zenodo.json` and `CITATION.cff` in this repo: both authors' names, ORCID if you have one
   (free at orcid.org, worth getting), title, licence. Commit.
5. On GitHub → **Releases** → **Draft a new release** → tag `v1.0.0` → title "Data and code for [paper title]" → Publish.
6. Within a few minutes Zenodo archives that exact snapshot and mints a DOI. You get two:
   - **Version DOI**: this exact release. **Cite this one in the paper.**
   - **Concept DOI**: always resolves to the newest version. Put this one in the README badge.
7. Copy the DOI badge Zenodo shows into the top of README.md. Commit.

**Practice first:** https://sandbox.zenodo.org works the same way and its DOIs are fake, so you can rehearse
steps 2–6 with no consequence.

## D. After the DOI

- Preprint (EarthArXiv) cites the Zenodo version DOI in its Data Availability statement.
- When the preprint has its DOI, add it to `.zenodo.json` → `related_identifiers` and make release `v1.0.1`.
- If a reviewer asks for changes, fix, then release `v1.1.0`. Each version keeps its own DOI; nothing is overwritten.

## E. Wording

A Zenodo DOI means *archived and citable*. It does not mean *peer-reviewed* or *published*.
Write: "Data and code are archived at Zenodo (doi:…)". Never "published" until a journal accepts the paper.
