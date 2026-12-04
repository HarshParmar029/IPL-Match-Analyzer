"""charts.py - the three required Matplotlib charts (each saved as a PNG)."""
import os

import matplotlib.pyplot as plt


def _finish(fig, folder, filename, show):
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, filename)
    fig.tight_layout()
    fig.savefig(path, dpi=140)
    if show:
        plt.show()
    plt.close(fig)
    return path


def wins_bar(an, folder="charts", show=False):
    """Bar chart: total wins of each team."""
    perf = an.team_performance().sort_values("Won", ascending=False)
    fig, ax = plt.subplots(figsize=(10, 5.5))
    ax.bar(perf["Team"], perf["Won"], color="#1F6F4A")
    ax.set_title("Wins by Each Team")
    ax.set_xlabel("Team")
    ax.set_ylabel("Matches won")
    plt.setp(ax.get_xticklabels(), rotation=40, ha="right")
    return _finish(fig, folder, "wins_bar.png", show)


def toss_pie(an, folder="charts", show=False):
    """Pie chart: did the toss winner win or lose the match?"""
    t = an.toss_analysis()
    fig, ax = plt.subplots(figsize=(6, 6))
    ax.pie([t["won"], t["lost"]], labels=["Toss winner won", "Toss winner lost"],
           autopct="%1.1f%%", startangle=90, colors=["#1F6F4A", "#B3202A"])
    ax.set_title("Toss Winner vs Match Result")
    return _finish(fig, folder, "toss_pie.png", show)


def season_line(an, folder="charts", show=False):
    """Line chart: matches played in each season."""
    s = an.matches_per_season()
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(s.index, s.values, marker="o", color="#14213D")
    ax.set_title("Matches Played in Each Season")
    ax.set_xlabel("Season")
    ax.set_ylabel("Matches played")
    ax.set_xticks(list(s.index))
    plt.setp(ax.get_xticklabels(), rotation=45)
    ax.grid(alpha=0.3)
    return _finish(fig, folder, "season_line.png", show)


def make_all(an, folder="charts", show=False):
    """Create all three charts and return their paths."""
    return [wins_bar(an, folder, show), toss_pie(an, folder, show), season_line(an, folder, show)]
