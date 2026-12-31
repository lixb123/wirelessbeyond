"""Regenerate WirelessBeyond figures under the updated Computer Networks style.

All plotted values are read directly from the existing CSV files.  The script
writes editable SVG, PDF vector files, and 1200 dpi PNG figures to figures/.
Run from this directory with ``python -B figure_revision.py``.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent / "tables"
FIG = ROOT.parent / "figures"
FIG.mkdir(exist_ok=True)

# Computer Networks style.  The mapping is stable across all figures.
BLUE = "#2F5FAE"       # primary/simple method
RED = "#C64245"        # value or positive delta
GREEN = "#2E8858"      # prefix/third strategy
DARK = "#4A4A4A"       # reference/deadline
NEG = BLUE             # negative delta
POS = RED              # positive delta
GRID = "#D7DCE2"
TEXT = "#1F1F1F"
METHODS = [
    ("Simple", BLUE, "s", "--"),
    ("Value", RED, "^", "-"),
    ("Deadline", DARK, "o", ":"),
    ("Prefix", GREEN, "D", "-."),
]

plt.rcParams.update({
    "svg.hashsalt": "WirelessBeyond",
    "font.family": "DejaVu Sans",
    "font.size": 8.5,
    "axes.labelsize": 9,
    "axes.titlesize": 9,
    "xtick.labelsize": 8,
    "ytick.labelsize": 8,
    "legend.fontsize": 8,
    "axes.linewidth": 0.8,
    "lines.linewidth": 1.7,
    "svg.fonttype": "none",
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "savefig.facecolor": "white",
    "figure.facecolor": "white",
})


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def save_figure(fig: plt.Figure, name: str) -> None:
    """Write separate vector and raster assets without altering plotted data."""
    fig.savefig(FIG / f"{name}.svg", metadata={"Creator": None, "Date": None})
    fig.savefig(FIG / f"{name}.pdf", metadata={"Creator": None, "Producer": None, "CreationDate": None})
    fig.savefig(FIG / f"{name}.png", dpi=1200, metadata={"Software": None})
    plt.close(fig)


def panel_label(ax: plt.Axes, label: str) -> None:
    ax.text(
        -0.075, 0.98, label, transform=ax.transAxes, ha="left", va="top",
        color=TEXT, fontsize=9, fontweight="bold", clip_on=False,
    )


def style_axis(ax: plt.Axes) -> None:
    ax.tick_params(direction="out", length=3, width=0.7, colors=TEXT)
    ax.grid(axis="y", color=GRID, linewidth=0.6, alpha=0.75)
    ax.set_axisbelow(True)


def plot_load() -> None:
    data = pd.read_csv(ROOT / "summary.csv")
    scenarios = ["light", "normal", "main", "heavy", "overload"]
    loads = [0.60, 0.90, 1.20, 1.65, 2.10]
    fig, axes = plt.subplots(2, 1, figsize=(7.05, 4.75), sharex=True)
    for name, color, marker, linestyle in METHODS:
        acc = [data.set_index(["scenario", "room", "policy"]).loc[(s, 1, name), "acc"] for s in scenarios]
        busy = [data.set_index(["scenario", "room", "policy"]).loc[(s, 1, name), "busy"] for s in scenarios]
        axes[0].plot(loads, acc, color=color, marker=marker, linestyle=linestyle,
                     markerfacecolor="white", markeredgewidth=1.2, markersize=5.2,
                     label=name)
        axes[1].plot(loads, busy, color=color, marker=marker, linestyle=linestyle,
                     markerfacecolor="white", markeredgewidth=1.2, markersize=5.2)
    panel_label(axes[0], "(a)")
    panel_label(axes[1], "(b)")
    axes[0].set_ylabel("On-time correct (%)")
    axes[1].set_ylabel("Byte-times per arrival")
    axes[1].set_xlabel("Nominal load")
    axes[1].set_xticks(loads)
    axes[1].set_xticklabels(["0.60", "0.90", "1.20", "1.65", "2.10"])
    for ax in axes:
        style_axis(ax)
        ax.margins(x=0.035)
    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="lower center", ncol=4, frameon=False,
               bbox_to_anchor=(0.5, 0.005), handlelength=2.2, columnspacing=1.4)
    fig.subplots_adjust(left=0.11, right=0.99, top=0.99, bottom=0.17, hspace=0.10)
    save_figure(fig, "load")


def plot_paired_and_cap() -> None:
    # Keep the same y order in both paired participant figures.
    people = pd.read_csv(ROOT / "people.csv")
    main = people.query("scenario == 'main' and room == 1")
    acc = main.pivot(index="user", columns="policy", values="acc")
    busy = main.pivot(index="user", columns="policy", values="busy")
    users = [f"U{u}" for u in acc.index]

    def two_panel(lefts, rights, xlabels, name, figure_labels=("(a)", "(b)")):
        fig, axes = plt.subplots(1, 2, figsize=(7.25, 3.55), sharey=True)
        for i, (left, right, xlabel) in enumerate(zip(lefts, rights, xlabels)):
            diff = (left - right).to_numpy(dtype=float)
            y = np.arange(len(users))
            colors = np.where(diff >= 0, POS, NEG)
            bars = axes[i].barh(y, diff, color=colors, edgecolor="white", linewidth=0.4, height=0.70)
            for bar, value in zip(bars, diff):
                bar.set_hatch("" if value >= 0 else "///")
                offset = 0.018 * float(np.ptp(np.r_[diff, 0.0]))
                axes[i].text(value + (offset if value >= 0 else -offset),
                             bar.get_y() + bar.get_height() / 2, f"{value:+.2f}",
                             ha="left" if value >= 0 else "right", va="center",
                             fontsize=7.3, color=TEXT)
            axes[i].axvline(0, color=TEXT, linewidth=0.9)
            axes[i].set_xlabel(xlabel)
            axes[i].set_yticks(y)
            panel_label(axes[i], figure_labels[i])
            style_axis(axes[i])
            axes[i].grid(axis="x", color=GRID, linewidth=0.6, alpha=0.75)
            axes[i].grid(axis="y", visible=False)
            # Keep the numeric annotations inside the exported canvas. Matplotlib
            # autoscaling does not include free-standing text objects.
            lo = min(0.0, float(np.min(diff)))
            hi = max(0.0, float(np.max(diff)))
            span = max(hi - lo, 1e-9)
            left_pad = span * (0.20 if lo < 0 else 0.055)
            right_pad = span * (0.20 if hi > 0 else 0.055)
            axes[i].set_xlim(lo - left_pad, hi + right_pad)
            if name == "cap" and i == 1:
                from matplotlib.ticker import MultipleLocator
                axes[i].xaxis.set_major_locator(MultipleLocator(0.04))
            axes[i].margins(y=0.05)
        axes[0].set_yticks(y)
        axes[0].set_yticklabels(users)
        axes[1].tick_params(labelleft=False)
        axes[0].set_ylabel("Room 1 participant")
        legend = [Patch(facecolor=POS, label="positive Δ"), Patch(facecolor=NEG, hatch="///", label="negative Δ")]
        fig.legend(legend, ["positive Δ", "negative Δ"], loc="lower center", ncol=2,
                   frameon=False, bbox_to_anchor=(0.5, 0.005), handlelength=1.4)
        fig.subplots_adjust(left=0.13, right=0.99, top=0.98, bottom=0.20, wspace=0.08)
        fig.canvas.draw()
        renderer = fig.canvas.get_renderer()
        for ax in axes:
            for t in ax.texts:
                if t.get_text().startswith(("+", "-")):
                    box = t.get_window_extent(renderer)
                    assert ax.bbox.xmin < box.xmin and box.xmax < ax.bbox.xmax, (name, t.get_text())
        save_figure(fig, name)

    two_panel(
        [acc["Value"], busy["Value"]],
        [acc["Simple"], busy["Simple"]],
        ["On-time correct, Value − Simple (pp)", "Byte-times, Value − Simple"],
        "paired",
    )

    if not (ROOT / "cap_people.csv").is_file():
        return

    cap_people = pd.read_csv(ROOT / "cap_people.csv")
    cap = cap_people.query("scenario == 'main' and room == 1")
    cap_acc = cap.pivot(index="user", columns="policy", values="acc")
    cap_busy = cap.pivot(index="user", columns="policy", values="busy")
    cap_users = [f"U{u}" for u in cap_acc.index]
    # The participant order is identical in the locked data.  Assert it rather than silently reordering.
    assert cap_users == users, (users, cap_users)
    two_panel(
        [cap_acc["Save"], cap_busy["Save"]],
        [cap_acc["BestGap"], cap_busy["BestGap"]],
        ["On-time correct, Save − BestGap (pp)", "Byte-times, Save − BestGap"],
        "cap",
    )


def main() -> None:
    plot_load()
    plot_paired_and_cap()
    inputs = ["summary.csv", "people.csv", "cap_people.csv", "cap_summary.csv"]
    manifest = {
        "script": str(Path(__file__).relative_to(ROOT.parent)),
        "figures": [
            {"name": n, "svg": sha256(FIG / f"{n}.svg"), "pdf": sha256(FIG / f"{n}.pdf"),
             "png": sha256(FIG / f"{n}.png")} for n in ["load", "paired", "cap"]
        ],
        "inputs": {p: sha256(ROOT / p) for p in inputs},
        "style": {
            "png_dpi": 1200,
            "svg_fonttype": "none",
            "palette": {"Simple": BLUE, "Value": RED, "Deadline": DARK, "Prefix": GREEN},
            "layout": "paired panels with panel labels and bottom legend",
        },
    }
    (ROOT.parent / "figure_revision_manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print("wrote", ", ".join(n for n in ["load", "paired", "cap"]))


if __name__ == "__main__":
    main()

