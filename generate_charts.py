"""
generate_charts.py
──────────────────
Generates all charts used in the CP468 bonus presentation:
  "The Future of AI in the Job Market"

Usage:
    python generate_charts.py

Output:
    charts/youth_unemployment.png
    charts/entry_level_decline.png
    charts/growing_roles.png
    charts/transition_gap.png

Requirements:
    pip install matplotlib pandas
"""

import os
import math
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import matplotlib.patches as FancyArrow
from matplotlib.patches import FancyArrowPatch

# ── Output directory ─────────────────────────────────────────────────────────
os.makedirs("charts", exist_ok=True)

# ── Colour palette (matches the slide deck) ──────────────────────────────────
NAVY    = "#0D1B2A"
NAVY2   = "#1B2B3B"
RED     = "#D62828"
ORANGE  = "#F77F00"
GOLD    = "#FCBF49"
TEAL    = "#0891B2"
GREEN   = "#16A34A"
ICE     = "#E8F4FD"
SLATE   = "#334155"
GRAY    = "#64748B"
WHITE   = "#FFFFFF"
MUTED   = "#A0B4C8"


def style_axis(ax, bg=NAVY2, grid_color="#2A3A4A", spine_color=MUTED):
    """Apply consistent dark-theme styling to an axis."""
    ax.set_facecolor(bg)
    ax.tick_params(colors=MUTED, labelsize=10)
    ax.xaxis.label.set_color(MUTED)
    ax.yaxis.label.set_color(MUTED)
    ax.title.set_color(WHITE)
    for spine in ax.spines.values():
        spine.set_edgecolor(spine_color)
        spine.set_linewidth(0.6)
    ax.grid(axis="y", color=grid_color, linewidth=0.6, linestyle="--", alpha=0.7)
    ax.grid(axis="x", visible=False)


# ════════════════════════════════════════════════════════════════════════════
# CHART 1 — Canadian Youth vs Adult Unemployment (2019–2024)
# ════════════════════════════════════════════════════════════════════════════
def chart_youth_unemployment():
    df = pd.read_csv("data/youth_unemployment_ca.csv")

    fig, ax = plt.subplots(figsize=(10, 5.5))
    fig.patch.set_facecolor(NAVY)
    style_axis(ax)

    ax.plot(df["year"], df["youth_15_24"], color=RED,  linewidth=3,
            marker="o", markersize=7, label="Youth (15–24)")
    ax.plot(df["year"], df["adult_25_54"], color=TEAL, linewidth=3,
            marker="s", markersize=7, label="Adult (25–54)")

    # Shade the gap
    ax.fill_between(df["year"], df["youth_15_24"], df["adult_25_54"],
                    alpha=0.12, color=RED)

    # Annotate 2024 endpoints
    ax.annotate(f"{df['youth_15_24'].iloc[-1]}%",
                xy=(df["year"].iloc[-1], df["youth_15_24"].iloc[-1]),
                xytext=(8, 4), textcoords="offset points",
                color=RED, fontsize=11, fontweight="bold")
    ax.annotate(f"{df['adult_25_54'].iloc[-1]}%",
                xy=(df["year"].iloc[-1], df["adult_25_54"].iloc[-1]),
                xytext=(8, -12), textcoords="offset points",
                color=TEAL, fontsize=11, fontweight="bold")

    ax.set_title("Canadian Youth vs. Adult Unemployment Rate (2019–2024)",
                 fontsize=14, fontweight="bold", color=WHITE, pad=14)
    ax.set_ylabel("Unemployment Rate (%)", color=MUTED)
    ax.set_ylim(0, 25)
    ax.set_xticks(df["year"])

    legend = ax.legend(loc="upper right", facecolor=NAVY2,
                       edgecolor=MUTED, labelcolor=WHITE, fontsize=11)

    note = ("Source: Statistics Canada, Table 14-10-0287-01. "
            "Note: 2020 values reflect COVID-19 impact.")
    fig.text(0.01, 0.01, note, color=MUTED, fontsize=8, style="italic")

    plt.tight_layout(rect=[0, 0.04, 1, 1])
    plt.savefig("charts/youth_unemployment.png", dpi=150,
                bbox_inches="tight", facecolor=NAVY)
    plt.close()
    print("✓  charts/youth_unemployment.png")


# ════════════════════════════════════════════════════════════════════════════
# CHART 2 — Entry-Level Job Postings Decline (Tech & Finance, Indexed)
# ════════════════════════════════════════════════════════════════════════════
def chart_entry_level_decline():
    df = pd.read_csv("data/entry_level_jobs_index.csv")

    fig, ax = plt.subplots(figsize=(11, 5.5))
    fig.patch.set_facecolor(NAVY)
    style_axis(ax)

    x = range(len(df))
    labels = df["period"].tolist()

    ax.plot(x, df["tech_swe_index"],     color=TEAL,   linewidth=3,
            marker="o", markersize=6, label="Entry-Level SWE (Tech)")
    ax.plot(x, df["finance_junior_index"], color=GOLD, linewidth=3,
            marker="s", markersize=6, label="Junior Finance Roles")

    # Reference line at 100
    ax.axhline(100, color=MUTED, linewidth=0.8, linestyle=":", alpha=0.6)
    ax.text(len(x) - 0.1, 101.5, "2022 baseline", color=MUTED,
            fontsize=8, ha="right", style="italic")

    # Annotate the end points
    ax.annotate(f"{int(df['tech_swe_index'].iloc[-1])}",
                xy=(len(x)-1, df["tech_swe_index"].iloc[-1]),
                xytext=(6, -2), textcoords="offset points",
                color=TEAL, fontsize=10, fontweight="bold")
    ax.annotate(f"{int(df['finance_junior_index'].iloc[-1])}",
                xy=(len(x)-1, df["finance_junior_index"].iloc[-1]),
                xytext=(6, 4), textcoords="offset points",
                color=GOLD, fontsize=10, fontweight="bold")

    ax.set_title("Entry-Level Job Postings: Tech & Finance (Indexed, 2019 = 100)",
                 fontsize=13, fontweight="bold", color=WHITE, pad=14)
    ax.set_ylabel("Index (2019 = 100)", color=MUTED)
    ax.set_ylim(40, 125)
    ax.set_xticks(list(x))
    ax.set_xticklabels(labels, rotation=40, ha="right", fontsize=8.5)

    legend = ax.legend(loc="lower left", facecolor=NAVY2,
                       edgecolor=MUTED, labelcolor=WHITE, fontsize=11)

    note = ("Sources: LinkedIn Economic Graph; Wall Street Oasis; Goldman Sachs Research. "
            "Values are illustrative indices reflecting reported directional trends.")
    fig.text(0.01, 0.01, note, color=MUTED, fontsize=8, style="italic")

    plt.tight_layout(rect=[0, 0.04, 1, 1])
    plt.savefig("charts/entry_level_decline.png", dpi=150,
                bbox_inches="tight", facecolor=NAVY)
    plt.close()
    print("✓  charts/entry_level_decline.png")


# ════════════════════════════════════════════════════════════════════════════
# CHART 3 — Fastest-Growing AI-Adjacent Roles (YoY %)
# ════════════════════════════════════════════════════════════════════════════
def chart_growing_roles():
    df = pd.read_csv("data/growing_roles.csv")
    df = df.sort_values("yoy_growth_pct", ascending=True)

    colors = [TEAL, GREEN, GOLD, ORANGE, RED, "#9333EA"][:len(df)]

    fig, ax = plt.subplots(figsize=(10, 5.5))
    fig.patch.set_facecolor(NAVY)
    style_axis(ax, grid_color="#2A3A4A")
    ax.grid(axis="x", color="#2A3A4A", linewidth=0.6,
            linestyle="--", alpha=0.7)
    ax.grid(axis="y", visible=False)

    bars = ax.barh(df["role"], df["yoy_growth_pct"],
                   color=colors, height=0.6, zorder=3)

    # Value labels
    for bar, val in zip(bars, df["yoy_growth_pct"]):
        ax.text(bar.get_width() + 1, bar.get_y() + bar.get_height() / 2,
                f"+{val}%", va="center", ha="left",
                color=WHITE, fontsize=11, fontweight="bold")

    ax.set_title("Fastest-Growing AI-Adjacent Roles (Year-over-Year, 2024–2025)",
                 fontsize=13, fontweight="bold", color=WHITE, pad=14)
    ax.set_xlabel("Year-over-Year Growth (%)", color=MUTED)
    ax.set_xlim(0, 105)
    ax.tick_params(axis="y", labelsize=10.5)

    note = "Sources: LinkedIn Economic Graph (2024); WEF Future of Jobs Report (2025)."
    fig.text(0.01, 0.01, note, color=MUTED, fontsize=8, style="italic")

    plt.tight_layout(rect=[0, 0.04, 1, 1])
    plt.savefig("charts/growing_roles.png", dpi=150,
                bbox_inches="tight", facecolor=NAVY)
    plt.close()
    print("✓  charts/growing_roles.png")


# ════════════════════════════════════════════════════════════════════════════
# CHART 4 — The Transition Gap (diagram)
# ════════════════════════════════════════════════════════════════════════════
def chart_transition_gap():
    fig, ax = plt.subplots(figsize=(11, 5))
    fig.patch.set_facecolor(NAVY)
    ax.set_facecolor(NAVY)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 5)
    ax.axis("off")

    # ── Three boxes ──────────────────────────────────────────────────────────
    boxes = [
        {"x": 0.3,  "label": "University\nDegree",  "sub": "Foundational knowledge\nbut limited applied AI skills",
         "fill": NAVY2, "edge": TEAL,   "label_color": WHITE},
        {"x": 3.65, "label": "THE\nGAP",            "sub": "No entry roles\nto build real-world skills",
         "fill": RED,   "edge": RED,    "label_color": WHITE},
        {"x": 7.0,  "label": "Mid-Level\nRole",     "sub": "Requires 2–3 years\nexperience you can't get",
         "fill": NAVY2, "edge": MUTED,  "label_color": MUTED},
    ]
    bw, bh = 2.6, 3.2
    for b in boxes:
        rect = mpatches.FancyBboxPatch(
            (b["x"], 0.9), bw, bh,
            boxstyle="round,pad=0.08",
            linewidth=2, edgecolor=b["edge"], facecolor=b["fill"]
        )
        ax.add_patch(rect)
        ax.text(b["x"] + bw / 2, 0.9 + bh - 0.55, b["label"],
                ha="center", va="top", fontsize=15, fontweight="bold",
                color=b["label_color"], multialignment="center")
        ax.text(b["x"] + bw / 2, 0.9 + 0.55, b["sub"],
                ha="center", va="bottom", fontsize=10.5, color=MUTED,
                style="italic", multialignment="center")

    # ── Arrows ───────────────────────────────────────────────────────────────
    arrow_kw = dict(arrowstyle="-|>", color=GOLD, lw=2.5,
                    mutation_scale=20)
    ax.annotate("", xy=(3.62, 2.5), xytext=(2.93, 2.5),
                arrowprops=dict(**arrow_kw))
    ax.annotate("", xy=(6.97, 2.5), xytext=(6.28, 2.5),
                arrowprops=dict(**arrow_kw))

    # ── Top title ────────────────────────────────────────────────────────────
    ax.text(5, 4.7, "The Transition Gap",
            ha="center", va="top", fontsize=20, fontweight="bold", color=WHITE)
    ax.text(5, 4.25, "Entry roles used to bridge this gap — now they don't exist",
            ha="center", va="top", fontsize=11.5, color=MUTED, style="italic")

    # ── "BLOCKED" annotation on the gap arrow ────────────────────────────────
    ax.text(4.98, 3.05, "[BLOCKED]  No bridge", ha="center", va="center",
            fontsize=10, color=RED, fontweight="bold")

    # ── Bottom note ──────────────────────────────────────────────────────────
    ax.text(5, 0.15,
            "AI automated the junior work. Remote work removed the mentorship justification. "
            "The bottom rung of the career ladder is gone.",
            ha="center", va="bottom", fontsize=9, color=MUTED, style="italic")

    plt.tight_layout()
    plt.savefig("charts/transition_gap.png", dpi=150,
                bbox_inches="tight", facecolor=NAVY)
    plt.close()
    print("✓  charts/transition_gap.png")


# ── Run all ──────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    print("Generating charts...\n")
    chart_youth_unemployment()
    chart_entry_level_decline()
    chart_growing_roles()
    chart_transition_gap()
    print("\nAll charts saved to charts/")
