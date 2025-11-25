import matplotlib
matplotlib.use("Agg")  # headless backend (no Tk needed)

import matplotlib.pyplot as plt
from typing import List
from parser import FileCoverage


def make_bar_figure(data: List[FileCoverage]):
    """
    Return a Matplotlib figure for per-file coverage as a color-coded bar chart.
    """
    files = [d.file for d in data]
    coverages = [d.coverage for d in data]

    colors = []
    for c in coverages:
        if c < 50:
            colors.append("red")       # low
        elif c < 80:
            colors.append("gold")      # medium
        else:
            colors.append("green")     # high

    fig, ax = plt.subplots(figsize=(10, 5))
    ax.bar(files, coverages, color=colors)
    ax.set_ylabel("Coverage (%)")
    ax.set_title("Test Coverage by File")
    ax.set_ylim(0, 100)
    ax.set_xticklabels(files, rotation=45, ha="right")
    fig.tight_layout()
    return fig


def make_overall_pie_figure(data: List[FileCoverage]):
    """
    Return a Matplotlib figure for overall covered vs missed lines.
    """
    total_covered = sum(d.covered for d in data)
    total_lines = sum(d.total for d in data)
    missed = total_lines - total_covered

    if total_lines == 0:
        total_covered = 0
        missed = 1  # avoid zero division in pie

    fig, ax = plt.subplots(figsize=(4, 4))
    ax.pie(
        [total_covered, missed],
        labels=["Covered", "Missed"],
        autopct="%1.1f%%",
        startangle=90,
    )
    ax.set_title("Overall Coverage")
    ax.axis("equal")
    return fig

