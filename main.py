"""main.py - menu-driven command-line version of the IPL Match Analyzer."""
from analyzer import IPLAnalyzer
import charts

DATA_PATH = "data/matches.csv"

MENU = """
===== IPL MATCH ANALYZER =====
1. Dataset overview
2. Team performance
3. Toss analysis
4. Venue analysis
5. Top Player of the Match winners
6. Head-to-head record
7. Show charts
8. Save report
0. Exit"""


def ask_until_valid(prompt, finder):
    """Keep asking until finder() accepts the input (type 'back' to cancel)."""
    while True:
        text = input(f"{prompt}\n>> ").strip()
        if text.lower() == "back":
            return None
        try:
            return finder(text)
        except ValueError as err:
            print(err)


def overview(an):
    ov = an.overview()
    print(f"\nRows: {ov['rows']}  Columns: {ov['columns']}  Seasons: {ov['seasons']}")
    print(ov["info"].to_string(index=False))
    print("\nCleaning steps:")
    for line in ov["log"]:
        print(" -", line)


def team_perf(an):
    print("\nOption 2: Team performance")
    print(an.team_performance().to_string(index=False))


def toss(an):
    t = an.toss_analysis()
    print("\nOption 3: Toss analysis")
    print(f"Matches with a winner      : {t['total']}")
    print(f"Toss winner won the match  : {t['won']}")
    print(f"Toss winner lost the match : {t['lost']}")
    print(f"Toss winner win percentage : {t['pct']:.2f}%")
    for choice, (n, w, p) in t["by_decision"].items():
        print(f"  Chose to {choice:<5}: {n} matches, won {w} ({p:.2f}%)")


def venue(an):
    print("\nOption 4: Venue analysis")
    name = ask_until_valid("Enter venue name (or 'back'):", an.find_venue)
    if name:
        v = an.venue_analysis(name)
        print(f"Venue                  : {v['venue']}")
        print(f"Matches with a winner  : {v['total']}")
        print(f"Won batting first      : {v['bat_won']} ({v['bat_pct']:.2f}%)")
        print(f"Won fielding first     : {v['field_won']} ({v['field_pct']:.2f}%)")


def players(an):
    print("\nOption 5: Top 10 Player of the Match winners")
    print(an.top_players().to_string(index=False))


def h2h(an):
    print("\nOption 6: Head-to-head record")
    a = ask_until_valid("Enter first team (or 'back'):", an.find_team)
    if a is None:
        return
    b = ask_until_valid("Enter second team (or 'back'):", an.find_team)
    if b is None:
        return
    try:
        r = an.head_to_head(a, b)
    except ValueError as err:
        print(err)
        return
    print(f"Matches played : {r['played']}")
    print(f"{r['a']} won : {r['a_won']}")
    print(f"{r['b']} won : {r['b_won']}")
    print(f"No result : {r['no_result']}")


def show_charts(an):
    for path in charts.make_all(an, "charts", show=True):
        print("Saved", path)


def save(an):
    name = input("Enter file name:\n>> ")
    try:
        print(f"Report saved to {an.save_report(name)}")
    except ValueError as err:
        print(err)


ACTIONS = {1: overview, 2: team_perf, 3: toss, 4: venue,
           5: players, 6: h2h, 7: show_charts, 8: save}


def main():
    try:
        an = IPLAnalyzer(DATA_PATH)
    except (FileNotFoundError, ValueError) as err:
        print("Error:", err)
        return
    while True:
        print(MENU)
        raw = input("Enter your choice:\n>> ").strip()
        try:
            choice = int(raw)
            if choice not in range(9):
                raise ValueError
        except ValueError:
            print("Invalid input. Please enter a number from 0 to 8.")
            continue
        if choice == 0:
            print("Thank you for using IPL Match Analyzer.")
            break
        ACTIONS[choice](an)


if __name__ == "__main__":
    main()
