"""Read the Mode-1 (red) markers off Fig 5 of Poovarodom et al. (2026), J. Earthquake Eng.

Rules: DECISIONS.md, 27 Oct 2026 (digitising rules), 30 Oct (counting unit, option B),
1 Nov (amendment: this script reads the markers; Rydvanali checks the overlay and 20 random markers).

Run:  python scripts/digitise_fig5.py
In:   data/private/literature/fig5/Poovarodom2026-page8-600dpi-08.png   (private, never committed)
Out:  data/private/literature/fig5/markers_script.csv     every detected red marker
      data/private/literature/fig5/overlay.png            every marker ringed and numbered (for the overlay check)
      data/private/literature/fig5/check20/               20 random close-ups + check20.csv (for the 20-marker check)
      data/inputs/measured_buildings.csv                  rows for gate V1 (git-ignored: private data)

Method, in plain words:
  1. Cut Fig 5 out of the page.
  2. Calibrate the axes on the printed labels 0 and 300 (height, m) and 0 and 7 (period, s). The figure has no tick
     marks, so the centre of each printed label is used as its position. The other labels are used as a check.
  3. Keep only pure-red pixels (Mode 1). Orange (ASCE 7-22), purple (AIJ 2004), blue (mode 2) and black (mode 3)
     are a different colour and drop out.
  4. Slide a ring the size of one marker over the red pixels; where the ring is mostly red, there is a marker.
  5. Markers joined by a red vertical line are one building: upper = 'longer', lower = 'shorter'.
     A lone marker = 'longer'. Three or more joined markers = 'chain' (pairing cannot be read; reported).
  Checks that a detection is a real circle (added after Rydvanali's 20-marker checks, DECISIONS 2 and 3 Nov):
  red all the way round; not inside a solid mass; and (3 Nov) a CLOSED ring, i.e. the white inside does not leak out.
"""
import csv
import sys
from pathlib import Path

import numpy as np
from matplotlib import image as mpimg
from scipy import ndimage as nd
from scipy.signal import fftconvolve

ROOT = Path(__file__).resolve().parents[1]
FIG = ROOT / "data" / "private" / "literature" / "fig5"
PAGE = FIG / "Poovarodom2026-page8-600dpi-08.png"
SOURCE = "Poovarodom et al. 2026, J. Earthq. Eng., Fig 5, digitised by script (scripts/digitise_fig5.py)"

CROP = (3700, 5250, 900, 3400)        # rows, rows, cols, cols of the 600 dpi page that contain Fig 5
EXCLUDE = [(150, 845, 440, 1042),     # legend box (crop coordinates: row0, row1, col0, col1)
           (390, 530, 1700, 2070)]    # red text 'T1 = 0.0202 H, R2 = 0.8924'
RING_IN, RING_OUT = 10.5, 14.5        # marker ring radii in pixels (measured on isolated markers)
THRESHOLD = 0.65                      # share of the ring that must be red
MERGE_PX = 3                          # peaks closer than this are one marker
LINK_DX = 2                           # max horizontal offset (px) for two markers on one vertical line (was 4 before 2 Nov)
DENSE_BELOW_M = 40                    # below this height markers overlap heavily: flagged
CLOSED_REACH_PX = 12                  # closed-ring test (3 Nov): empty inside may reach at most this far from the centre
WHITE_MIN = 200                       # a pixel is 'paper' if all three colour values are above this
SEED = 20261101                       # pre-registered seed for the 20-marker check (DECISIONS 1 Nov)


def load():
    if not PAGE.exists():
        sys.exit(f"Missing {PAGE}. It is private and stays on Rydvanali's computer.")
    im = mpimg.imread(PAGE)
    im = (im[..., :3] * 255).astype(int) if im.max() <= 1 else im[..., :3].astype(int)
    r0, r1, c0, c1 = CROP
    return im[r0:r1, c0:c1]


def label_centres(dark, axis):
    """Centres of the printed axis labels: y labels left of the frame, x labels below it."""
    if axis == "y":
        band = dark[:, 300:432].any(1)
    else:
        band = dark[1440:1520, :].any(0)
    lab, n = nd.label(band)
    groups = [np.nonzero(lab == i)[0] for i in range(1, n + 1)]
    return groups


def calibrate(img):
    dark = img.max(2) < 110
    yg = label_centres(dark, "y")
    yc = [g.mean() for g in yg if g.max() < 1470]           # 7, 6, ..., 0 from top to bottom
    assert len(yc) == 8, f"expected 8 period labels, found {len(yc)}"
    # x labels: digits of one number lie within ~20 px of each other
    xg = label_centres(dark, "x")
    nums, cur = [], [xg[0]]
    for g in xg[1:]:
        if g.min() - cur[-1].max() < 30:
            cur.append(g)
        else:
            nums.append(cur); cur = [g]
    nums.append(cur)
    xc = [(n[0].min() + n[-1].max()) / 2 for n in nums if n[0].min() > 400]   # drop the y-axis '0'
    assert len(xc) == 7, f"expected 7 height labels, found {len(xc)}"
    x0, x300 = xc[0], xc[-1]
    y7, y0 = yc[0], yc[-1]
    cal = dict(px_per_m=(x300 - x0) / 300.0, x0=x0, px_per_s=(y0 - y7) / 7.0, y0=y0)
    # check: the middle labels must sit where the calibration puts them (linear axes)
    cal["x_label_residual_m"] = float(max(abs((x - x0) / cal["px_per_m"] - 50 * i) for i, x in enumerate(xc)))
    cal["y_label_residual_s"] = float(max(abs((y0 - y) / cal["px_per_s"] - (7 - i)) for i, y in enumerate(yc)))
    return cal


def red_mask(img):
    r, g, b = img[..., 0], img[..., 1], img[..., 2]
    return (r > 150) & (r - g > 60) & (np.abs(g - b) < 40)


def detect(red, img):
    R = int(RING_OUT) + 2
    yy, xx = np.mgrid[-R:R + 1, -R:R + 1]
    d = np.hypot(yy, xx)
    ring = ((d >= RING_IN) & (d <= RING_OUT)).astype(float)
    ring /= ring.sum()
    score = fftconvolve(red.astype(float), ring[::-1, ::-1], mode="same")
    keep = np.zeros_like(red, bool)
    keep[160:1426, 442:2121] = True                         # inside the plot frame
    for a, b_, c, e in EXCLUDE:
        keep[a:b_, c:e] = False
    score[~keep] = 0
    peak = (score >= nd.maximum_filter(score, size=11) - 1e-6) & (score > THRESHOLD)
    lab, n = nd.label(nd.binary_dilation(peak, iterations=MERGE_PX // 2 + 1))
    pts = []
    for i in range(1, n + 1):
        ys, xs = np.nonzero(peak & (lab == i))
        pts.append((ys.mean(), xs.mean(), float(score[ys, xs].max())))
    # Filled markers (the highlighted government office building) are solid red discs. A ring slid
    # half onto a disc also scores high, so any other peak within one marker width of a filled
    # disc's centre is an artefact of that disc and is dropped.
    disc = ((d <= RING_IN)).astype(float); disc /= disc.sum()
    fill = fftconvolve(red.astype(float), disc[::-1, ::-1], mode="same")
    solid_lab, _ = nd.label(fill > 0.9)
    def solid(p):
        """A filled marker leaves a round solid patch about one marker wide (22-27 px each way);
        overlapping open rings in crowded areas leave irregular patches of other sizes."""
        i = solid_lab[int(round(p[0])), int(round(p[1]))]
        if i == 0:
            return False
        ys, xs = np.nonzero(solid_lab == i)
        return 22 <= np.ptp(ys) + 1 <= 27 and 22 <= np.ptp(xs) + 1 <= 27
    filled = [p for p in pts if solid(p)]
    pts = [p for p in pts if p in filled or
           all(np.hypot(p[0] - f[0], p[1] - f[1]) > 2 * RING_OUT for f in filled)]
    # Added 2 Nov 2026 after Rydvanali's 20-marker check (check 15: a ring placed where there is no circle,
    # only regression-line dots and vertical lines; check 4: a ring placed inside a solid red mass of
    # overlapping circles). A real open circle is red all the way round and empty inside.
    #   (a) all-round test: split the ring into 16 slices; no more than 2 slices in a row (45 degrees) may be
    #       nearly empty (< 30% red). Lines and dots crossing an empty spot leave long empty arcs.
    #   (b) not-a-solid-mass test: the inner disc (radius < 7 px, ignoring the vertical line) must be under 65%
    #       red, unless the marker is a filled one. Inside a mass of overlapping circles it is nearly all red.
    ang = np.arctan2(yy, xx)
    band = (d >= RING_IN) & (d <= RING_OUT)
    inner = (d <= 7) & (np.abs(xx) > 3)
    def real_circle(p):
        y, x = int(round(p[0])), int(round(p[1]))
        win = red[y - R:y + R + 1, x - R:x + R + 1]
        if win.shape != band.shape:
            return False
        slices = [win[band & (ang >= a) & (ang < a + np.pi / 8)].mean() for a in np.linspace(-np.pi, np.pi, 17)[:-1]]
        empty = [v < 0.3 for v in slices]
        run = longest = 0
        for e in empty + empty:                      # twice round, so a gap across the start is counted
            run = run + 1 if e else 0
            longest = max(longest, run)
        return longest <= 2 and win[inner].mean() < 0.65
    pts = [p for p in pts if p in filled or real_circle(p)]
    # Added 3 Nov 2026 after Rydvanali's second 20-marker check (check 5, M018 at 34.2 m: a ring placed on a
    # white hole between neighbouring circles, with no circle of its own). A real open circle is a CLOSED ring:
    # the white paper inside it is walled in by the ring. Starting from the white pixels within 6 px of the
    # centre, follow connected white paper outwards; any coloured pixel (red, blue, black, orange, purple) is a
    # wall. If the white reaches further than CLOSED_REACH_PX from the centre, the inside leaks out through a
    # gap, so there is no circle centred here, and the detection is dropped. Filled markers are exempt; a
    # detection with (almost) no white inside (reach < 8 px: inside a solid red mass, where no one can see whether
    # a circle is there) is kept and flagged 'solid_mass' in main(), and reported.
    # Threshold set on this figure: every closed ring reaches 8.1-10.8 px (inner ring radius about 10.5 px); the
    # dropped detections reach 13.6 px or more (no value lies between 10.8 and 13.6).
    white = img.min(2) > WHITE_MIN
    Rc = 30
    yc, xc = np.mgrid[-Rc:Rc + 1, -Rc:Rc + 1]
    dc = np.hypot(yc, xc)
    def reach(p):
        y, x = int(round(p[0])), int(round(p[1]))
        w = white[y - Rc:y + Rc + 1, x - Rc:x + Rc + 1]
        if w.shape != dc.shape:
            return np.inf
        lab, _ = nd.label(w)
        seeds = set(lab[(dc <= 6) & w].ravel()) - {0}
        return float(dc[np.isin(lab, list(seeds))].max()) if seeds else 0.0
    pts = [(p[0], p[1], p[2], reach(p)) for p in pts]
    return [p for p in pts if p[:3] in [f[:3] for f in filled] or p[3] <= CLOSED_REACH_PX]


def linked(red, a, b):
    """True if markers a and b sit on one vertical red line.

    Tightened on 2 Nov 2026 (after the 20-marker check), to split groups of circles that only touch:
      - the two centres must be within LINK_DX px horizontally;
      - the line runs centre to centre, so it must be visible inside BOTH circles (just below the upper
        centre and just above the lower centre, on at least 4 of 6 rows);
      - where the circles do not touch, the gap between them must be bridged by red on >= 90% of rows,
        and the line's own centre in that gap must be within 1.5 px of the two marker centres.
    """
    (ya, xa, *_), (yb, xb, *_) = sorted([a, b])
    if abs(xa - xb) > LINK_DX:
        return False
    x = int(round((xa + xb) / 2))
    ia, ib = int(round(ya)), int(round(yb))
    # at least 4 of the 6 rows (another drawn line crossing the circle can hide the red line for a row or two)
    if not (red[ia + 3:ia + 9, x - 1:x + 2].any(1).sum() >= 4 and red[ib - 8:ib - 2, x - 1:x + 2].any(1).sum() >= 4):
        return False
    top, bot = int(ya + RING_OUT + 1), int(yb - RING_OUT - 1)
    if bot <= top:                                          # rings touch or overlap
        return True
    strip = red[top:bot, x - 5:x + 6]
    if strip[:, 3:8].any(1).mean() < 0.9:
        return False
    cols = strip.sum(0).astype(float)
    centre = (cols * np.arange(-5, 6)).sum() / max(cols.sum(), 1)
    return abs(centre) <= 1.5


def main():
    img = load()
    cal = calibrate(img)
    red = red_mask(img)
    pts = detect(red, img)
    H = lambda x: (x - cal["x0"]) / cal["px_per_m"]
    T = lambda y: (cal["y0"] - y) / cal["px_per_s"]

    # group markers joined by vertical lines (union-find)
    parent = list(range(len(pts)))
    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]; i = parent[i]
        return i
    for i in range(len(pts)):
        for j in range(i + 1, len(pts)):
            if linked(red, pts[i], pts[j]):
                parent[find(i)] = find(j)
    groups = {}
    for i in range(len(pts)):
        groups.setdefault(find(i), []).append(i)
    order = sorted(groups.values(), key=lambda g: (np.mean([pts[i][1] for i in g]), min(pts[i][0] for i in g)))

    rows = []
    for b, g in enumerate(order, start=1):
        g = sorted(g, key=lambda i: pts[i][0])              # top (longest period) first
        kind = {1: "single", 2: "pair"}.get(len(g), "chain")
        for k, i in enumerate(g):
            y, x, s, reach = pts[i]
            role = "longer" if k == 0 and kind != "chain" else ("shorter" if kind == "pair" else
                                                               ("chain" if kind == "chain" else "longer"))
            h, t = H(x), T(y)
            flags = []
            if h < DENSE_BELOW_M:
                flags.append("dense_region")
            if s < 0.8:
                flags.append("weak_match")
            if reach < 8 and s < 0.99:           # (almost) no white inside, and not a clean filled disc
                flags.append("solid_mass")
            rows.append(dict(marker_id=f"M{len(rows)+1:03d}", building=f"B{b:03d}", group=kind, role=role,
                             height_m=round(h, 1), T_s=round(t, 3), ring_score=round(s, 2),
                             px_x=round(x + CROP[2], 1), px_y=round(y + CROP[0], 1), flags=";".join(flags)))

    with open(FIG / "markers_script.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader(); w.writerows(rows)

    # gate V1 input (git-ignored). v1_set per DECISIONS 27 Oct (150 m rule) and 30 Oct (option B)
    out = ROOT / "data" / "inputs" / "measured_buildings.csv"
    with open(out, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["building_id", "name", "height_m", "storeys", "T_measured_s", "direction", "condition",
                    "source", "role", "v1_set", "flags"])
        for r in rows:
            if r["role"] == "longer":
                v = "verdict" if r["height_m"] >= 150 else ("ambiguous" if r["height_m"] > 142 else "secondary_only")
            elif r["role"] == "chain":
                v = "unresolved_chain"
            else:
                v = "secondary_only"
            w.writerow([f"{r['building']}-{r['marker_id']}", r["building"], r["height_m"], "", r["T_s"],
                        "first mode, direction not given", "ambient", SOURCE, r["role"], v, r["flags"]])

    overlay(img, rows)
    check20(img, rows, cal)

    # R8 positive control: least-squares slope through the origin on every Mode-1 marker
    h = np.array([r["height_m"] for r in rows]); t = np.array([r["T_s"] for r in rows])
    a = float((h * t).sum() / (h * h).sum())
    n_build = len(order)
    print(f"Calibration: {cal['px_per_m']:.3f} px/m, {cal['px_per_s']:.2f} px/s; "
          f"label residuals {cal['x_label_residual_m']:.2f} m, {cal['y_label_residual_s']:.3f} s")
    print(f"Markers: {len(rows)}  buildings (groups): {n_build}  "
          f"pairs {sum(len(g)==2 for g in order)}, singles {sum(len(g)==1 for g in order)}, "
          f"chains {sum(len(g)>2 for g in order)}")
    print(f"R6 count check: {n_build} groups vs 112 buildings in the paper")
    print(f"R8 slope through origin: a = {a:.4f} (paper 0.0202; difference {100*(a/0.0202-1):+.1f}%; limit 3%)")


def overlay(img, rows):
    from PIL import Image, ImageDraw
    im = Image.fromarray(img.astype("uint8")); dr = ImageDraw.Draw(im)
    for r in rows:
        x, y = r["px_x"] - CROP[2], r["px_y"] - CROP[0]
        col = {"longer": (0, 160, 0), "shorter": (0, 120, 255), "chain": (255, 0, 255)}[r["role"]]
        dr.ellipse([x - 19, y - 19, x + 19, y + 19], outline=col, width=3)
        dr.text((x + 20, y - 8), r["marker_id"][1:], fill=col)
    im.save(FIG / "overlay.png")


def check20(img, rows, cal):
    """20 random markers, each in a close-up with labelled grid lines, for Rydvanali to read by eye."""
    from PIL import Image, ImageDraw
    d = FIG / "check20"; d.mkdir(exist_ok=True)
    rng = np.random.default_rng(SEED)
    pick = sorted(rng.choice(len(rows), size=min(20, len(rows)), replace=False))
    with open(d / "check20.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["check_no", "marker_id", "image", "your_height_m", "your_period_s"])
        for k, i in enumerate(pick, start=1):
            r = rows[i]
            x, y = r["px_x"] - CROP[2], r["px_y"] - CROP[0]
            half = 90
            x0, y0 = int(x - half), int(y - half)
            tile = Image.fromarray(img[max(y0, 0):y0 + 2 * half, max(x0, 0):x0 + 2 * half].astype("uint8"))
            tile = tile.resize((tile.width * 4, tile.height * 4), Image.NEAREST); dr = ImageDraw.Draw(tile)
            # grid every 5 m and every 0.1 s, labelled
            hmin = (x0 - cal["x0"]) / cal["px_per_m"]; hmax = (x0 + 2 * half - cal["x0"]) / cal["px_per_m"]
            for hv in np.arange(np.ceil(hmin / 5) * 5, hmax, 5):
                px = (cal["x0"] + hv * cal["px_per_m"] - max(x0, 0)) * 4
                dr.line([(px, 0), (px, tile.height)], fill=(150, 150, 150), width=1)
                dr.text((px + 3, tile.height - 14), f"{hv:.0f} m", fill=(0, 0, 0))
            tmax = (cal["y0"] - y0) / cal["px_per_s"]; tmin = (cal["y0"] - y0 - 2 * half) / cal["px_per_s"]
            for tv in np.arange(np.ceil(tmin * 10) / 10, tmax, 0.1):
                py = (cal["y0"] - tv * cal["px_per_s"] - max(y0, 0)) * 4
                dr.line([(0, py), (tile.width, py)], fill=(150, 150, 150), width=1)
                dr.text((3, py + 2), f"{tv:.1f} s", fill=(0, 0, 0))
            cx, cy = (x - max(x0, 0)) * 4, (y - max(y0, 0)) * 4
            dr.line([(cx - 120, cy - 120), (cx - 62, cy - 62)], fill=(0, 160, 0), width=5)   # arrow to the marker
            dr.line([(cx - 10, cy), (cx + 10, cy)], fill=(0, 200, 255), width=2)          # small cross on the
            dr.line([(cx, cy - 10), (cx, cy + 10)], fill=(0, 200, 255), width=2)          # script's marker centre
            name = f"check{k:02d}.png"; tile.save(d / name)
            w.writerow([k, r["marker_id"], name, "", ""])


if __name__ == "__main__":
    main()
