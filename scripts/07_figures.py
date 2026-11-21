"""Step 7: every figure in the paper, generated from results only (never edited by hand).

Run:  python scripts/07_figures.py
Out:  figures/fig1_period_axis.png ... fig7_districts.png (whichever inputs exist)
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.colors import LogNorm, TwoSlopeNorm

from resonance import config, grid

EXPOSED = "#cf222e"      # one colour for "in resonance" in every map
BASE = "#d0d7de"         # built cells, not in resonance
ZOOM_KM = (660.0, 680.0, 1510.0, 1530.0)   # central Bangkok (x0, x1, y0, y1), km UTM 47N

INK, MUTED, GRID = "#1f2328", "#6e7781", "#d0d7de"
plt.rcParams.update({
    "font.size": 9, "axes.edgecolor": MUTED, "axes.labelcolor": INK, "xtick.color": MUTED,
    "ytick.color": MUTED, "axes.spines.top": False, "axes.spines.right": False,
    "savefig.dpi": 300, "savefig.bbox": "tight",
})
# Fixed series order: same formula always gets the same colour in every figure.
SERIES = {"thai_H": "#0969da", "thai_N": "#54aeff", "asce_other": "#bc4c00", "asce_mrf": "#fb8f44"}
LABEL = {"thai_H": "Thai, T = 0.019H", "thai_N": "Thai, T = 0.069N",
         "asce_other": "ASCE 7, other systems", "asce_mrf": "ASCE 7, concrete MRF"}


def extent():
    transform, width, height, _ = grid.analysis_grid()
    x0, y1 = transform.c, transform.f
    return [x0 / 1e3, (x0 + width * transform.a) / 1e3, (y1 + height * transform.e) / 1e3, y1 / 1e3]


def districts_xy():
    """District outlines in km UTM 47N, or None if the file is missing."""
    p = config.INPUTS / "districts.geojson"
    if not p.exists():
        return None
    import geopandas as gpd
    return gpd.read_file(p).to_crs(config.ANALYSIS_CRS)


def draw_districts(ax, d, lw=0.4):
    if d is None:
        return
    for geom in d.geometry:
        polys = getattr(geom, "geoms", [geom])
        for poly in polys:
            x, y = poly.exterior.xy
            ax.plot(np.asarray(x) / 1e3, np.asarray(y) / 1e3, color=INK, lw=lw, alpha=0.7)


def lonlat_to_km(lon, lat):
    from pyproj import Transformer
    t = Transformer.from_crs("EPSG:4326", config.ANALYSIS_CRS, always_xy=True)
    x, y = t.transform(np.asarray(lon, float), np.asarray(lat, float))
    return np.asarray(x) / 1e3, np.asarray(y) / 1e3


def read_points(path):
    return pd.read_csv(path, comment="#")


def map_axes(ax, title):
    ax.set_title(title, loc="left", color=INK)
    ax.set_xlabel("Easting (km, UTM 47N)")
    ax.set_ylabel("Northing (km)")
    ax.set_aspect("equal")


def fig1(D, F):
    """The whole argument on one axis: amplified band vs building and site periods."""
    Ts = grid.read(D / "site_T.tif")
    fig, ax = plt.subplots(figsize=(6.5, 3.2))
    for lo, hi in config.AMPLIFIED_BANDS_S:
        ax.axvspan(lo, hi, color="#eaeef2", zorder=0)
        ax.text(np.sqrt(lo * hi), 1.02, f"{lo:g}\u2013{hi:g} s", transform=ax.get_xaxis_transform(),
                ha="center", color=MUTED)
    ax.text(0.99, 1.09, "grey: bands amplified in Bangkok, 28 Mar 2025", transform=ax.transAxes,
            ha="right", color=MUTED, fontsize=7)
    bins = np.logspace(-1.3, 1.1, 60)
    for name in ("thai_H", "asce_other"):
        T = grid.read(D / f"period_{name}.tif")
        T = T[~np.isnan(T)]
        if T.size:
            ax.hist(T, bins=bins, histtype="step", lw=2, color=SERIES[name], label=f"Buildings: {LABEL[name]}",
                    weights=np.full(T.size, 1 / T.size))
    built = ~np.isnan(grid.read(D / f"period_{config.PRIMARY_FORMULA}.tif"))
    s = Ts[built & ~np.isnan(Ts)]
    if s.size:
        ax.hist(s, bins=bins, histtype="step", lw=2, ls="--", color=INK, label="Site period",
                weights=np.full(s.size, 1 / s.size))
    ax.set_xscale("log")
    ax.set_xlabel("Period (s)")
    ax.set_ylabel("Share of 100 m cells")
    ax.grid(axis="y", color=GRID, lw=0.5)
    ax.legend(frameon=False, fontsize=8)
    fig.savefig(F / "fig1_period_axis.png")
    plt.close(fig)


def fig_map(arr, fname, title, cbar_label, cmap="Blues", norm=None):
    fig, ax = plt.subplots(figsize=(5.5, 5))
    im = ax.imshow(arr, extent=extent(), cmap=cmap, norm=norm, interpolation="nearest")
    map_axes(ax, title)
    cb = fig.colorbar(im, ax=ax, shrink=0.8)
    cb.set_label(cbar_label)
    fig.savefig(fname)
    plt.close(fig)


def fig3(D, F):
    """Site-period layer, with the measurement sites it was built from and the independent V3 stations."""
    Ts = grid.read(D / "site_T.tif")
    fig, ax = plt.subplots(figsize=(5.8, 5))
    im = ax.imshow(Ts, extent=extent(), cmap="Greens", interpolation="nearest")
    draw_districts(ax, districts_xy(), lw=0.3)
    pts = config.INPUTS / "site_periods_points.csv"
    if pts.exists():
        p = read_points(pts)
        x, y = lonlat_to_km(p.lon, p.lat)
        ax.scatter(x, y, s=7, color=INK, lw=0, label=f"Sites used for the layer (n = {len(p)})")
    st = config.INPUTS / "hvsr_stations.csv"
    if st.exists():
        q = read_points(st)
        x, y = lonlat_to_km(q.lon, q.lat)
        e = extent()
        inside = (x >= e[0]) & (x <= e[1]) & (y >= e[2]) & (y <= e[3])
        ax.scatter(x[inside], y[inside], s=60, marker="^", color="white", edgecolor=INK, lw=1.2,
                   label=f"Independent check stations, V3 (n = {int(inside.sum())})")
        for xi, yi, n in zip(x[inside], y[inside], q.station[inside]):
            ax.annotate(n, (xi, yi), xytext=(4, 4), textcoords="offset points", fontsize=7, color=INK)
    e = extent()
    ax.set_xlim(e[0], e[1]); ax.set_ylim(e[2], e[3])
    map_axes(ax, "Site period (~1 s peak, microtremor measurements)")
    ax.legend(frameon=True, fontsize=7, loc="lower left", framealpha=0.9)
    cb = fig.colorbar(im, ax=ax, shrink=0.8)
    cb.set_label("Site period (s)")
    fig.savefig(F / "fig3_site_period.png")
    plt.close(fig)


def fig4(D, F):
    """Where buildings and ground are in step: whole box and central zoom, district outlines."""
    R = grid.read(D / "R_index.tif")
    lo, hi = config.RESONANCE_WINDOW
    built = np.where(~np.isnan(R), 1.0, np.nan)
    exposed = np.where((R >= lo) & (R <= hi), 1.0, np.nan)
    n_exp = int(np.nansum(exposed))
    d = districts_xy()
    fig, axes = plt.subplots(1, 2, figsize=(10, 5))
    for ax, zoom in zip(axes, (False, True)):
        ax.imshow(built, extent=extent(), cmap=matplotlib.colors.ListedColormap([BASE]), interpolation="nearest")
        ax.imshow(exposed, extent=extent(), cmap=matplotlib.colors.ListedColormap([EXPOSED]), interpolation="nearest")
        draw_districts(ax, d, lw=0.35 if not zoom else 0.6)
        if zoom:
            ax.set_xlim(ZOOM_KM[0], ZOOM_KM[1]); ax.set_ylim(ZOOM_KM[2], ZOOM_KM[3])
            map_axes(ax, "(b) Central Bangkok (zoom of the box in a)")
        else:
            e = extent()
            ax.set_xlim(e[0], e[1]); ax.set_ylim(e[2], e[3])
            x0, x1, y0, y1 = ZOOM_KM
            ax.plot([x0, x1, x1, x0, x0], [y0, y0, y1, y1, y0], color=INK, lw=1, ls="--")
            map_axes(ax, "(a) Whole study area")
    from matplotlib.patches import Patch
    axes[0].legend(handles=[Patch(color=EXPOSED, label=f"In resonance, {lo} \u2264 R \u2264 {hi} ({n_exp} cells)"),
                            Patch(color=BASE, label="Built, not in resonance")],
                   frameon=True, fontsize=7, loc="lower left", framealpha=0.9)
    fig.suptitle(f"Cells where building and site periods match (T = 0.019H, 100 m cells)", x=0.06, ha="left", color=INK)
    fig.tight_layout()
    fig.savefig(F / "fig4_resonance_index.png")
    plt.close(fig)


def fig7(R, F):
    """H1: how concentrated the exposed cells are among Bangkok's districts."""
    p = R / "exposure_by_district.csv"
    if not p.exists():
        return
    d = pd.read_csv(p).sort_values("exposed_cells_central", ascending=False)
    d = d[d.exposed_cells_central > 0]
    tot = d.exposed_cells_central.sum()
    cum = d.exposed_cells_central.cumsum() / tot * 100
    k = int((cum < 50).sum() + 1)
    top = d.head(15)
    fig, ax = plt.subplots(figsize=(6.5, 4))
    colors = [EXPOSED if i < k else "#8c959f" for i in range(len(top))]
    ax.bar(range(len(top)), top.exposed_cells_central, color=colors)
    ax.set_xticks(range(len(top)))
    ax.set_xticklabels(top.district, rotation=60, ha="right", fontsize=7)
    ax.set_ylabel("Cells in resonance")
    ax2 = ax.twinx()
    ax2.plot(range(len(top)), cum.head(15), color=INK, marker="o", ms=3, lw=1.2)
    ax2.axhline(50, color=MUTED, ls=":", lw=1)
    ax2.set_ylim(0, 100)
    ax2.set_ylabel("Cumulative share (%)")
    ax2.spines["right"].set_visible(True)
    ax.set_title(f"Districts with cells in resonance: {k} of 50 hold half "
                 f"({int(tot)} cells inside Bangkok; {50 - len(d)} districts have none)", loc="left", color=INK, fontsize=8)
    ax.grid(axis="y", color=GRID, lw=0.5)
    fig.savefig(F / "fig7_districts.png")
    plt.close(fig)


def v1_verdict_errors(R):
    """Errors (%) of the primary formula for the 8 V1 verdict buildings, ordered by height.
    Returns a list of (height, [errors]). One error per building, except where the error depends on how the
    four 205 m chain markers are paired (CHAIN_RULE 'two_pairs', all three pairings, DECISIONS 10 Nov):
    the first chain building is always the 6.055 s marker; the second is 3.337 s in one pairing and 5.528 s in
    the other two."""
    col = f"relerr_{config.PRIMARY_FORMULA}"
    d = pd.read_csv(R / "gate_v1.csv")
    if "in_verdict" in d.columns:
        base = d[d.in_verdict.astype(str) == "True"]
    else:                                    # older or synthetic V1 tables: every row is a verdict row
        base = d
    out = [(h, [e]) for h, e in base[["height_m", col]].values]
    if "v1_set" in d.columns:
        ch = d[(d.v1_set == "unresolved_chain") & (d.height_m >= 150)].sort_values("T_measured_s", ascending=False)
    else:
        ch = d.iloc[0:0]
    if len(ch) == 4:
        e = ch[col].values            # markers ordered 1st..4th by period
        out.append((ch.height_m.iloc[0], [e[0]]))          # longest marker: its building in every pairing
        out.append((ch.height_m.iloc[0] + 1e-6, sorted({e[1], e[2]})))   # 2nd building: 2nd or 3rd marker
    out.sort(key=lambda t: t[0])
    return [(h, np.array(es) * 100) for h, es in out]


def fig5(R, F):
    panels = []
    if (R / "gate_v1.csv").exists():
        panels.append("v1")
    if (R / "gate_v2_cells.csv").exists():
        panels.append("v2")
    if not panels:
        return
    fig, axes = plt.subplots(1, len(panels), figsize=(3.4 * len(panels), 3.3), squeeze=False)
    for ax, p in zip(axes[0], panels):
        if p == "v1":
            # Only the authors' result is shown: % error of T = 0.019H for the 8 verdict buildings
            # (all >= 150 m), ordered by height but unlabelled. Measured periods and heights from the
            # private 2026 paper are NOT plotted (DECISIONS 17 Nov 2026, option B).
            rows = v1_verdict_errors(R)
            tol = config.V1_TOLERANCE * 100
            ax.axhspan(-tol, tol, color=GRID, alpha=0.6, lw=0)
            ax.axhline(0, color=INK, lw=0.8)
            lo_ok = hi_ok = 0
            for i, (_, es) in enumerate(rows, start=1):
                ok = np.abs(es) <= tol
                if len(es) > 1:
                    ax.plot([i, i], [es.min(), es.max()], color=MUTED, lw=1, ls=":")
                for e, k in zip(es, ok):
                    ax.scatter(i, e, s=40, zorder=3, color=SERIES["thai_H"] if k else EXPOSED,
                               marker="o" if k else "X", facecolors="none" if len(es) > 1 and k else None)
                lo_ok += int(ok.all()); hi_ok += int(ok.any())
            n = len(rows)
            need = int(np.ceil(config.V1_REQUIRED_FRACTION * n)) if hasattr(config, "V1_REQUIRED_FRACTION") else int(np.ceil(2 * n / 3))
            ax.set_xticks(range(1, n + 1))
            ax.set_xlim(0.4, n + 0.6)
            ax.set_xlabel("Building (all \u2265 150 m, ordered by height)")
            ax.set_ylabel("Error of T = 0.019H (%)")
            within = f"{lo_ok}\u2013{hi_ok}" if lo_ok != hi_ok else f"{lo_ok}"
            ax.set_title(f"V1: {within} of {n} within \u00b125%\n(pass needs {need}) \u2192 FAIL"
                         if hi_ok < need else f"V1: {within} of {n} within \u00b125%", loc="left", color=INK)
            ax.set_ylim(-45, 50)
            from matplotlib.lines import Line2D
            ax.legend(handles=[Line2D([], [], marker="o", ls="", color=SERIES["thai_H"], label="within \u00b125%"),
                               Line2D([], [], marker="X", ls="", color=EXPOSED, label="outside \u00b125%"),
                               Line2D([], [], color=MUTED, ls=":", label="205 m chain: depends on pairing")],
                      frameon=False, fontsize=7, loc="upper left", ncol=1)
        else:
            d = pd.read_csv(R / "gate_v2_cells.csv")
            ax.scatter(d.osm_mean_height_m, d.ghsl_height_m, s=10, color=SERIES["thai_H"], alpha=0.6)
            m = max(d.osm_mean_height_m.max(), d.ghsl_height_m.max()) * 1.05
            ax.plot([0, m], [0, m], color=INK, lw=1)
            ax.set_xlabel("OSM mean height in cell (m)")
            ax.set_ylabel("GHSL height (m)")
            ax.set_title("V2: GHSL vs OpenStreetMap heights\n(cells with \u2265 3 OSM buildings)", loc="left", color=INK)
        ax.grid(color=GRID, lw=0.5)
    fig.tight_layout()
    fig.savefig(F / "fig5_validation.png")
    plt.close(fig)


def fig6(R, F):
    p = R / "sensitivity.csv"
    if not p.exists():
        return
    d = pd.read_csv(p)
    d = d[d.storey_height_m.isna() | (d.storey_height_m == config.STOREY_HEIGHT_M)]
    fig, ax = plt.subplots(figsize=(5.5, 3.2))
    wins = sorted({(lo, hi) for lo, hi in zip(d.window_lo, d.window_hi)}, key=lambda w: w[1] / w[0])
    pos = {w: i for i, w in enumerate(wins)}
    for name, g in d.groupby("formula", sort=False):
        xs = [pos[(lo, hi)] for lo, hi in zip(g.window_lo, g.window_hi)]
        ax.plot(xs, g.exposed_fraction_central * 100, marker="o", ms=5, lw=2, color=SERIES[name], label=LABEL[name])
    ax.axvline(pos[tuple(config.RESONANCE_WINDOW)], color=MUTED, lw=1, ls=":")
    ax.set_xticks(range(len(wins)))
    ax.set_xticklabels([f"{lo:.2f}\u2013{hi:.2f}" for lo, hi in wins])
    ax.set_xlabel("Resonance window (R range counted as 'in resonance'; dotted = pre-registered)")
    ax.set_ylabel("Built cells in resonance (%)")
    ax.grid(axis="y", color=GRID, lw=0.5)
    ax.legend(frameon=False, fontsize=8)
    fig.savefig(F / "fig6_sensitivity.png")
    plt.close(fig)


def main():
    config.ensure_dirs()
    D, F, R = config.DERIVED, config.FIGURES, config.RESULTS
    fig1(D, F)
    fig_map(grid.read(D / f"period_{config.PRIMARY_FORMULA}.tif"), F / "fig2_building_period.png",
            "Estimated building period, T = 0.019H (100 m cell averages)", "Period (s)", norm=LogNorm())
    fig3(D, F)
    fig4(D, F)
    fig5(R, F)
    fig6(R, F)
    fig7(R, F)
    print("Figures written to", F)


if __name__ == "__main__":
    main()
