"""Regenerate the three result figures from tools/figures/figdata.json.

figdata.json holds, for each model and task|condition, the per-task means
(dinp, dout: % change vs. own free; rec: recall %; exc: excess files; q: correct /6)
and the per-run values used in the appendix figure (runs_inp: % of own free mean;
runs_rec: recall %). Recall is computed over reported files (T03 over 17).

Usage: python make_figures.py [out_dir]
"""
import json
import os
import sys
from statistics import mean

import matplotlib

matplotlib.use("pdf")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Patch
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "..", "..", "Figures")
D = json.load(open(os.path.join(HERE, "figdata.json")))

plt.rcParams.update({
    "font.family": "serif",
    "font.serif": ["Times New Roman", "Liberation Serif", "Nimbus Roman", "DejaVu Serif"],
    "mathtext.fontset": "stix",
    "font.size": 8.5,
    "axes.titlesize": 9.5,
    "axes.labelsize": 9,
    "xtick.labelsize": 8,
    "ytick.labelsize": 8,
    "legend.fontsize": 8,
    "pdf.fonttype": 42,
    "axes.linewidth": 0.8,
})

TASKS = ["T01", "T03", "T05", "T02", "T04"]          # feature first, then spec change
FEAT, SPEC = ["T01", "T03", "T05"], ["T02", "T04"]
ALL = ["T01", "T02", "T03", "T04", "T05"]
CONDS = ["free", "index", "links", "full"]
MODELS = ["claude", "gemini"]
MODEL_NAME = {"claude": "claude-sonnet-5.5-medium", "gemini": "gemini-4-hydrogen-high"}
SHORT = {"claude": "Claude", "gemini": "Gemini"}
TASK_TAG = {"T01": "ID", "T03": "Sem", "T05": "Wf", "T02": "Rule", "T04": "Pol"}
TASK_LABEL = {"T01": "Explicit ID", "T03": "Semantic", "T05": "Workflow", "T02": "Rule Chg.", "T04": "Policy Chg."}
ORACLE = {"T01": 10, "T03": 17, "T05": 11, "T02": 25, "T04": 52}
MARK = {"free": "o", "index": "s", "links": "^", "full": "D"}
NAME = {"free": "Free", "index": "Index", "links": "Links", "full": "Full"}


def cell(m, t, c):
    return D[m][f"{t}|{c}"]


def macro(m, c, f, tasks=ALL):
    return mean(cell(m, t, c)[f] for t in tasks)


def grid(ax):
    ax.grid(True, ls=":", lw=0.5, color="#aaaaaa")
    ax.set_axisbelow(True)


# ---------------------------------------------------------------- Fig. overview
def fig_overview():
    fig, axes = plt.subplots(1, 2, figsize=(6.97, 3.13))
    arrow_style = {"index": ("--", "#777777"), "links": ("-.", "#777777"), "full": ("-", "#333333")}
    msize = {"free": 7, "index": 6.5, "links": 7, "full": 7}
    for ax, f, title, ylab, ylim in [
        (axes[0], "rec", "(a) Cost vs. Artifact Recall", "Artifact Recall (%)", (65, 81)),
        (axes[1], "q", "(b) Cost vs. Check-Question Accuracy", "Correct Questions (out of 6)", (4.25, 5.22)),
    ]:
        grid(ax)
        ax.axvline(100, ls=":", color="#333333", lw=1)
        for m in MODELS:
            pts = {c: (100 + macro(m, c, "dinp"), macro(m, c, f)) for c in CONDS}
            for c in ["index", "links", "full"]:
                ls, col = arrow_style[c]
                ax.annotate("", xy=pts[c], xytext=pts["free"],
                            arrowprops=dict(arrowstyle="-|>", ls=ls, color=col, lw=1.1 if c != "full" else 1.4,
                                            shrinkA=5, shrinkB=5, mutation_scale=9))
            for c in CONDS:
                x, y = pts[c]
                ax.plot(x, y, MARK[c], ms=msize[c], mec="black", mew=1.3,
                        mfc=("#222222" if m == "claude" else "white"), zorder=5)
            # labels
            span = ylim[1] - ylim[0]
            for c in CONDS:
                x, y = pts[c]
                txt = "Free" if c == "free" else f"{NAME[c]} ({macro(m, c, 'dinp'):.0f}%)"
                ax.text(*label_pos(m, f, c, x, y, span), txt, fontsize=7.5)
        ax.set_xlim(45, 108)
        ax.set_ylim(*ylim)
        ax.set_title(title)
        ax.set_ylabel(ylab)
    fig.supxlabel("Phase-1 Input Tokens (% of Own Free)", fontsize=9, y=0.02)
    handles = [
        Line2D([], [], marker="o", ls="none", mfc="white", mec="black", label="Free (baseline)"),
        Line2D([], [], marker="s", ls="--", color="black", mfc="white", label="Index only"),
        Line2D([], [], marker="^", ls="-.", color="black", mfc="white", label="Links only"),
        Line2D([], [], marker="D", ls="-", color="black", mfc="white", label="Full SpecRefer"),
        Patch(fc="#222222", ec="black", label="Filled: " + MODEL_NAME["claude"]),
        Patch(fc="white", ec="black", label="Open: " + MODEL_NAME["gemini"]),
    ]
    fig.legend(handles=handles, ncol=3, loc="upper center", frameon=False, bbox_to_anchor=(0.5, 1.0),
               columnspacing=1.2, handletextpad=0.4)
    fig.tight_layout(rect=(0, 0.03, 1, 0.86))
    fig.savefig(os.path.join(OUT, "fig_overview_tradeoff.pdf"))
    plt.close(fig)


def label_pos(m, f, c, x, y, span):
    """Hand-tuned label offsets (x in % units, y as a fraction of the axis span)."""
    d = span
    if c == "free":
        return (x - 2.5, y + 0.045 * d) if not (f == "q" and m == "gemini") else (x - 2.5, y - 0.08 * d)
    table = {
        ("rec", "claude", "index"): (-9.5, 0.03), ("rec", "claude", "links"): (1.5, -0.03),
        ("rec", "claude", "full"): (-12.5, 0.0), ("rec", "gemini", "index"): (-4, 0.045),
        ("rec", "gemini", "links"): (-6, -0.075), ("rec", "gemini", "full"): (-12.3, -0.04),
        ("q", "claude", "index"): (-15, 0.03), ("q", "claude", "links"): (-15, 0.05),
        ("q", "claude", "full"): (0, -0.085), ("q", "gemini", "index"): (-11, 0.08),
        ("q", "gemini", "links"): (-1, -0.07), ("q", "gemini", "full"): (-4, -0.11),
    }
    dx, dy = table[(f, m, c)]
    return x + dx, y + dy * d


# ---------------------------------------------------------------- Fig. components
def main_effects(m, f, pct):
    mm = {c: macro(m, c, f) for c in CONDS}
    idx = ((mm["index"] - mm["free"]) + (mm["full"] - mm["links"])) / 2
    lnk = ((mm["links"] - mm["free"]) + (mm["full"] - mm["index"])) / 2
    if pct:  # excess: % of own free macro mean
        idx, lnk = 100 * idx / mm["free"], 100 * lnk / mm["free"]
    return idx, lnk


def fig_components():
    fig = plt.figure(figsize=(6.88, 3.08))
    ax = fig.add_axes([0.135, 0.17, 0.355, 0.75])
    cax = fig.add_axes([0.50, 0.17, 0.015, 0.75])
    bx = fig.add_axes([0.695, 0.17, 0.27, 0.75])

    rows = [(m, t) for m in MODELS for t in TASKS]
    vals = np.array([[cell(m, t, c)["dinp"] for c in ["index", "links", "full"]] for m, t in rows])
    cmap = plt.get_cmap("gray")
    norm = matplotlib.colors.Normalize(vmin=-60, vmax=0)
    shown = np.where(vals > 0, np.nan, vals)
    im = ax.imshow(shown, cmap=cmap, norm=norm, aspect="auto")
    for i in range(vals.shape[0]):
        for j in range(vals.shape[1]):
            v = vals[i, j]
            if v > 0:
                ax.add_patch(plt.Rectangle((j - 0.5, i - 0.5), 1, 1, fc="white", ec="#999999", hatch="////", lw=0))
                ax.text(j, i, f"+{v:.1f}%", ha="center", va="center", fontsize=7.5, fontweight="bold",
                        bbox=dict(fc="white", ec="none", pad=0.5))
            else:
                ax.text(j, i, f"{v:.1f}%", ha="center", va="center", fontsize=7.5,
                        color="white" if v < -40 else "black")
    ax.axhline(2.5, color="#222222", ls="--", lw=1)
    ax.axhline(7.5, color="#222222", ls="--", lw=1)
    ax.axhline(4.5, color="black", lw=2)
    ax.set_yticks(range(len(rows)), [f"{SHORT[m]} {t} ({TASK_TAG[t]})" for m, t in rows])
    ax.set_xticks(range(3), ["Index only\nvs. Free", "Links only\nvs. Free", "Full SpecRefer\nvs. Free"])
    ax.tick_params(length=0)
    ax.set_title("(a) Per-Task Input Change (Hatched = Increase)")
    cb = fig.colorbar(im, cax=cax)
    cb.set_label("Input Reduction vs. Own Free (%)")

    metrics = [("Input Tokens\n(% Free)", "dinp", False), ("Output Tokens\n(% Free)", "dout", False),
               ("Excess Specs\n(% Free)", "exc", True), ("Artifact Recall\n(pp)", "rec", False)]
    styles = [("claude", 0, dict(fc="#222222", ec="black"), "Claude: Index"),
              ("claude", 1, dict(fc="#999999", ec="black"), "Claude: Links"),
              ("gemini", 0, dict(fc="#dddddd", ec="black", hatch="///"), "Gemini: Index"),
              ("gemini", 1, dict(fc="white", ec="black", hatch="..."), "Gemini: Links")]
    h = 0.19
    for gi, (lab, f, pct) in enumerate(metrics):
        for si, (m, which, st, _) in enumerate(styles):
            v = main_effects(m, f, pct)[which]
            y = gi + (si - 1.5) * h
            bx.barh(y, v, height=h, lw=0.8, **st)
            bx.text(v + (1.2 if v >= 0 else -1.2), y, f"{v:+.1f}" if v >= 0 else f"{v:.1f}",
                    ha="left" if v >= 0 else "right", va="center", fontsize=7)
    bx.axvline(0, color="black", lw=0.8)
    bx.set_yticks(range(len(metrics)), [x[0] for x in metrics])
    bx.invert_yaxis()
    bx.set_xlim(-50, 58)
    bx.set_xlabel("Effect Size (% of Own Free, or pp for Recall)")
    bx.set_title("(b) Component Main Effects (Within-Model)", fontsize=9)
    grid(bx)
    bx.legend(handles=[Patch(label=l, lw=0.8, **st) for *_, st, l in styles], loc="upper right",
              fontsize=6.5, handlelength=1.6, borderpad=0.3, labelspacing=0.3, framealpha=1, edgecolor="#555555")
    fig.savefig(os.path.join(OUT, "fig_component_effects.pdf"))
    plt.close(fig)


# ---------------------------------------------------------------- Fig. per task
def fig_per_task():
    fig, axes = plt.subplots(2, 2, figsize=(6.88, 4.78), sharex=True)
    face = {"free": "white", "index": "#cccccc", "links": "#888888", "full": "black"}
    off = {"free": -0.27, "index": -0.09, "links": 0.09, "full": 0.27}
    panels = [("claude", "runs_inp", "(a) Relative Input Tokens", "Input Tokens (% of Free)", (0, 155)),
              ("claude", "runs_rec", "(b) Artifact Recall", "Artifact Recall (%)", (0, 113)),
              ("gemini", "runs_inp", "(c) Relative Input Tokens", "Input Tokens (% of Free)", (0, 155)),
              ("gemini", "runs_rec", "(d) Artifact Recall", "Artifact Recall (%)", (0, 113))]
    for ax, (m, f, title, ylab, ylim) in zip(axes.flat, panels):
        grid(ax)
        ax.axhline(100, ls=":", color="#333333", lw=1)
        ax.axvline(2.5, ls="--", color="#555555", lw=1)
        for i, t in enumerate(TASKS):
            for c in CONDS:
                runs = cell(m, t, c)[f]
                x = i + off[c]
                ax.plot([x, x], [min(runs), max(runs)], color="#555555", lw=1, zorder=2)
                ax.plot([x] * len(runs), runs, "o", ms=2.8, color="#888888", alpha=0.6, mec="none", zorder=3)
                ax.plot(x, mean(runs), MARK[c], ms=7 if c != "full" else 6.5, mfc=face[c], mec="black",
                        mew=1, zorder=4)
        ax.set_ylim(*ylim)
        ax.set_xlim(-0.5, 4.5)
        ax.set_yticks(range(0, 141 if f == "runs_inp" else 101, 20))
        ax.set_title(f"{title}: {MODEL_NAME[m]}")
        ax.set_ylabel(ylab)
        ax.text(1.0, ylim[1] * 0.955, "Feature Implementation", ha="center", va="top", style="italic", fontsize=8)
        ax.text(3.5, ylim[1] * 0.955, "Spec Change", ha="center", va="top", style="italic", fontsize=8)
    for ax in axes[1]:
        ax.set_xticks(range(5), [f"{t}\n{TASK_LABEL[t]}\n(|O|={ORACLE[t]})" for t in TASKS])
    handles = [Line2D([], [], marker=MARK[c], ls="none", mfc=face[c], mec="black", ms=7,
                      label={"free": "Free", "index": "Index only", "links": "Links only", "full": "Full SpecRefer"}[c])
               for c in CONDS]
    handles.append(Line2D([], [], marker="o", ms=3, color="#555555", mfc="#888888", mec="none",
                          label="n=5 runs & [min, max]"))
    fig.legend(handles=handles, ncol=5, loc="upper center", frameon=False, bbox_to_anchor=(0.5, 1.0))
    fig.tight_layout(rect=(0, 0, 1, 0.95))
    fig.savefig(os.path.join(OUT, "fig_per_task_tokens_recall.pdf"))
    plt.close(fig)


if __name__ == "__main__":
    fig_overview()
    fig_components()
    fig_per_task()
    for m in MODELS:
        for f, pct in [("dinp", False), ("dout", False), ("exc", True), ("rec", False)]:
            print(m, f, ["%.2f" % v for v in main_effects(m, f, pct)])
