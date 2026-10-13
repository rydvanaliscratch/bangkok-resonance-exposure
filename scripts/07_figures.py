"""Step 7: every figure in the paper, generated from results only (never edited by hand).

Run:  python scripts/07_figures.py
Out:  figures/fig1_period_axis.png ... fig6_sensitivity.png (whichever inputs exist)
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


def map_axes(ax, title):
    ax.set_title(title, loc="left", color=INK)
    ax.set_xlabel("Easting (km, UTM 47N)")
    ax.set_ylabel("Northing (km)")
    ax.set_aspect("equal")


def fig1(D, F):
    """The whole argument on one axis: amplified band vs building and site periods."""
    Ts = grid.read(D / "site_T.tif")
    fig, ax = plt.subplots(figsize=(6.5, 3.2))
    lo, hi = config.AMPLIFIED_BAND_S
    ax.axvspan(lo, hi, color="#eaeef2", zorder=0)
    ax.text(np.sqrt(lo * hi), 1.02, "band amplified in 2025", transform=ax.get_xaxis_transform(),
            ha="center", color=MUTED)
    bins = np.logspace(-1.3, 1.1, 60)
    for name in ("thai_H", "asce_other"):
        T = grid.read(D / f"period_{name}.tif")
        T = T[~np.isnan(T)]
        if T.size:
            ax.hist(T, bins=bins, histtype="step", lw=2, color=SERIES[name], label=f"Buildings: {LABEL[name]}",
                    weights=np.full(T.size, 1 / T.size))
    s = Ts[~np.isnan(Ts)]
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


def fig4(D, F):
    R = grid.read(D / "R_index.tif")
    lo, hi = config.RESONANCE_WINDOW
    fig, ax = plt.subplots(figsize=(5.5, 5))
    logR = np.log2(R)
    lim = 3.0  # colour scale saturates at R = 1/8 and R = 8
    im = ax.imshow(logR, extent=extent(), cmap="PuOr_r", norm=TwoSlopeNorm(0, -lim, lim), interpolation="nearest")
    exposed = np.where((R >= lo) & (R <= hi), 1.0, np.nan)
    ax.imshow(exposed, extent=extent(), cmap=matplotlib.colors.ListedColormap([INK]), interpolation="nearest")
    map_axes(ax, f"Resonance index R = T_building / T_site ({config.PRIMARY_FORMULA})\n"
                 f"black = in resonance ({lo} \u2264 R \u2264 {hi})")
    cb = fig.colorbar(im, ax=ax, shrink=0.8, extend="both")
    cb.set_label("log\u2082 R  (< 0: building period shorter than site)")
    fig.savefig(F / "fig4_resonance_index.png")
    plt.close(fig)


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
            d = pd.read_csv(R / "gate_v1.csv")
            for name in ("thai_H", "asce_other"):
                ax.scatter(d.T_measured_s, d[f"T_{name}"], s=28, color=SERIES[name], label=LABEL[name],
                           edgecolor="white", linewidth=1)
            m = np.nanmax([d.T_measured_s.max(), d.T_thai_H.max(), d.T_asce_other.max()]) * 1.1
            x = np.array([0, m])
            ax.plot(x, x, color=INK, lw=1)
            ax.fill_between(x, x * (1 - config.V1_TOLERANCE), x * (1 + config.V1_TOLERANCE), color=GRID, alpha=0.5, lw=0)
            ax.set_xlabel("Measured period (s)")
            ax.set_ylabel("Predicted period (s)")
            ax.set_title(f"V1: formula vs measured (band ±{config.V1_TOLERANCE:.0%})", loc="left", color=INK)
            ax.legend(frameon=False, fontsize=7)
        else:
            d = pd.read_csv(R / "gate_v2_cells.csv")
            ax.scatter(d.osm_mean_height_m, d.ghsl_height_m, s=10, color=SERIES["thai_H"], alpha=0.6)
            m = max(d.osm_mean_height_m.max(), d.ghsl_height_m.max()) * 1.05
            ax.plot([0, m], [0, m], color=INK, lw=1)
            ax.set_xlabel("OSM mean height in cell (m)")
            ax.set_ylabel("GHSL height (m)")
            ax.set_title("V2: GHSL vs OSM heights", loc="left", color=INK)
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
    for name, g in d.groupby("formula", sort=False):
        width = np.log(g.window_hi / g.window_lo)
        ax.plot(width, g.exposed_fraction_central * 100, marker="o", ms=5, lw=2, color=SERIES[name], label=LABEL[name])
    ax.axvline(np.log(config.RESONANCE_WINDOW[1] / config.RESONANCE_WINDOW[0]), color=MUTED, lw=1, ls=":")
    ax.set_xlabel("Resonance window width, ln(hi / lo)")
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
            f"Estimated building period ({config.PRIMARY_FORMULA})", "Period (s)", norm=LogNorm())
    fig_map(grid.read(D / "site_T.tif"), F / "fig3_site_period.png", "Site period", "Period (s)", cmap="Greens")
    fig4(D, F)
    fig5(R, F)
    fig6(R, F)
    print("Figures written to", F)


if __name__ == "__main__":
    main()
