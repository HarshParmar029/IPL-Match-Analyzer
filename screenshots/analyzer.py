"""analyzer.py - core logic of the IPL Match Analyzer.

Contains the IPLAnalyzer class (loading, cleaning and analysis with
Pandas + NumPy) and small helper functions used for cleaning.
"""
import difflib
import os
import re

import numpy as np
import pandas as pd

# Old team names -> current names (so one franchise = one team name)
TEAM_ALIASES = {
    "Delhi Daredevils": "Delhi Capitals",
    "Kings XI Punjab": "Punjab Kings",
    "Royal Challengers Bangalore": "Royal Challengers Bengaluru",
    "Rising Pune Supergiants": "Rising Pune Supergiant",
    "Pune Warriors India": "Pune Warriors",
}

# Normalised venue key (lowercase, letters/digits only) -> one standard name
VENUE_ALIASES = {
    "feroz shah kotla": "Arun Jaitley Stadium",
    "feroz shah kotla ground": "Arun Jaitley Stadium",
    "punjab cricket association stadium": "Punjab Cricket Association IS Bindra Stadium",
    "punjab cricket association is bindra stadium": "Punjab Cricket Association IS Bindra Stadium",
    "is bindra stadium": "Punjab Cricket Association IS Bindra Stadium",
    "rajiv gandhi international stadium": "Rajiv Gandhi International Stadium",
    "rajiv gandhi intl cricket stadium": "Rajiv Gandhi International Stadium",
    "ma chidambaram stadium": "MA Chidambaram Stadium",
    "m a chidambaram stadium": "MA Chidambaram Stadium",
    "sardar patel stadium": "Narendra Modi Stadium",
    "narendra modi stadium": "Narendra Modi Stadium",
    "m chinnaswamy stadium": "M Chinnaswamy Stadium",
    "wankhede stadium": "Wankhede Stadium",
    "brabourne stadium": "Brabourne Stadium",
    "eden gardens": "Eden Gardens",
    "sawai mansingh stadium": "Sawai Mansingh Stadium",
    "dr dy patil sports academy": "Dr DY Patil Sports Academy",
    "maharashtra cricket association stadium": "Maharashtra Cricket Association Stadium",
    "vidarbha cricket association stadium": "Vidarbha Cricket Association Stadium",
    "himachal pradesh cricket association stadium": "HPCA Stadium",
}

REQUIRED_COLUMNS = ("season", "team1", "team2", "toss_winner",
                    "toss_decision", "winner", "venue")


def clean_season(value):
    """Make season a single int year: '2007/08' -> 2008, '2020' -> 2020."""
    text = str(value).strip()
    if text == "2020/21":          # the 2020 season (played in the UAE) is labelled 2020/21
        return 2020                # without this, 2020 and 2021 merge into one season
    if "/" in text:
        start, end = text.split("/")
        end = end if len(end) == 4 else start[:2] + end
        return int(end)
    return int(float(text))


def clean_venue(value):
    """Remove the ', City' part and merge different spellings of a stadium."""
    if pd.isna(value):
        return "Unknown"
    name = str(value).split(",")[0].strip()
    key = re.sub(r"\s+", " ", re.sub(r"[^a-z0-9]", " ", name.lower())).strip()
    return VENUE_ALIASES.get(key, name)


class IPLAnalyzer:
    """Loads matches.csv, cleans it and answers all analysis questions."""

    def __init__(self, path="data/matches.csv"):
        self.path = path
        self.cleaning_log = []          # list of strings shown to the user
        self.raw = self._load()
        self.df = self._clean()
        # matches that have a winner (no-result matches are excluded)
        self.decided = self.df[self.df["winner"].notna()].copy()

    # ---------- loading ----------
    def _load(self):
        if not os.path.exists(self.path):
            raise FileNotFoundError(
                f"Dataset not found at '{self.path}'. Download matches.csv from "
                "the Kaggle 'IPL Complete Dataset' and put it in the data/ folder.")
        try:
            raw = pd.read_csv(self.path)
        except (pd.errors.ParserError, pd.errors.EmptyDataError, UnicodeDecodeError) as exc:
            raise ValueError(f"Could not read the CSV file: {exc}") from exc
        missing = [c for c in REQUIRED_COLUMNS if c not in raw.columns]
        if missing:
            raise ValueError(f"matches.csv is missing required column(s): {', '.join(missing)}")
        return raw

    # ---------- cleaning ----------
    def _clean(self):
        df = self.raw.copy()
        before = len(df)
        df = df.drop_duplicates().reset_index(drop=True)
        if before != len(df):
            self.cleaning_log.append(f"Removed {before - len(df)} duplicate row(s).")

        for col in df.select_dtypes(include="object").columns:
            df[col] = df[col].str.strip()                      # remove stray spaces
        df["toss_decision"] = df["toss_decision"].str.lower()

        for col in ("team1", "team2", "toss_winner", "winner"):
            df[col] = df[col].replace(TEAM_ALIASES)
        self.cleaning_log.append("Merged renamed teams (e.g. Delhi Daredevils -> Delhi Capitals).")

        df["venue"] = df["venue"].apply(clean_venue)
        self.cleaning_log.append("Standardised venue names (removed city suffix, merged spellings).")

        df["season"] = df["season"].apply(clean_season)
        self.cleaning_log.append("Converted season values to a single year (2007/08 -> 2008).")

        for col in ("player_of_match", "city"):
            if col in df.columns:
                n = int(df[col].isna().sum())
                if n:
                    df[col] = df[col].fillna("Unknown")
                    self.cleaning_log.append(f"Filled {n} missing '{col}' value(s) with 'Unknown'.")
        n = int(df["winner"].isna().sum())
        self.cleaning_log.append(
            f"{n} match(es) have no winner (no result) - kept in the data, "
            "excluded from win percentages.")

        # batting first / fielding first team (derived column)
        other = np.where(df["toss_winner"] == df["team1"], df["team2"], df["team1"])
        df["bat_first"] = np.where(df["toss_decision"] == "bat", df["toss_winner"], other)
        return df

    # ---------- 1. overview ----------
    def overview(self):
        info = pd.DataFrame({"Column": self.raw.columns,
                             "Data type": [str(t) for t in self.raw.dtypes],
                             "Missing values": self.raw.isna().sum().values})
        return {"rows": len(self.raw), "columns": self.raw.shape[1],
                "seasons": f"{self.df['season'].min()} - {self.df['season'].max()}",
                "info": info, "log": self.cleaning_log,
                "head": self.raw.head(5)}

    # ---------- 3. team performance ----------
    def team_performance(self):
        d = self.decided
        played = pd.concat([d["team1"], d["team2"]]).value_counts()
        out = pd.DataFrame({"Team": played.index, "Played": played.values})
        out["Won"] = out["Team"].map(d["winner"].value_counts()).fillna(0).astype(int)
        out["Win %"] = np.round(out["Won"] / out["Played"] * 100, 2)
        return out.sort_values("Win %", ascending=False).reset_index(drop=True)

    # ---------- 4. toss ----------
    def toss_analysis(self):
        d = self.decided
        total = len(d)
        won = int((d["toss_winner"] == d["winner"]).sum())
        by_decision = {}
        for choice in ("bat", "field"):
            sub = d[d["toss_decision"] == choice]
            w = int((sub["toss_winner"] == sub["winner"]).sum())
            by_decision[choice] = (len(sub), w, round(w / len(sub) * 100, 2) if len(sub) else 0.0)
        return {"total": total, "won": won, "lost": total - won,
                "pct": round(won / total * 100, 2) if total else 0.0,
                "by_decision": by_decision}

    # ---------- 5. venue ----------
    def venues(self):
        return sorted(self.df["venue"].unique())

    def find_venue(self, name):
        """Case-insensitive lookup. Raises ValueError with suggestions if not found."""
        lookup = {v.lower(): v for v in self.venues()}
        key = name.strip().lower()
        if key in lookup:
            return lookup[key]
        close = difflib.get_close_matches(key, list(lookup), n=3, cutoff=0.5)
        hint = f" Did you mean: {', '.join(lookup[c] for c in close)}?" if close else ""
        raise ValueError("Venue not found." + hint)

    def venue_analysis(self, name):
        venue = self.find_venue(name)
        d = self.decided[self.decided["venue"] == venue]
        bat_won = int((d["winner"] == d["bat_first"]).sum())
        total = len(d)
        field_won = total - bat_won
        pct = lambda x: round(x / total * 100, 2) if total else 0.0
        return {"venue": venue, "total": total, "bat_won": bat_won, "bat_pct": pct(bat_won),
                "field_won": field_won, "field_pct": pct(field_won)}

    def venue_table(self, min_matches=1):
        rows = [self.venue_analysis(v) for v in self.venues()]
        t = pd.DataFrame(rows)
        t = t[t["total"] >= min_matches].sort_values("total", ascending=False)
        return t.rename(columns={"venue": "Venue", "total": "Matches", "bat_won": "Won batting first",
                                 "bat_pct": "Bat first %", "field_won": "Won fielding first",
                                 "field_pct": "Field first %"}).reset_index(drop=True)

    # ---------- 6. players ----------
    def top_players(self, n=10):
        d = self.df[self.df["player_of_match"].notna() & (self.df["player_of_match"] != "Unknown")]
        top = d["player_of_match"].value_counts().head(n)
        return pd.DataFrame({"Rank": range(1, len(top) + 1), "Player": top.index, "Awards": top.values})

    # ---------- 7. head to head ----------
    def teams(self):
        return sorted(set(self.df["team1"]) | set(self.df["team2"]))

    def find_team(self, name):
        name = TEAM_ALIASES.get(name.strip(), name.strip())
        lookup = {t.lower(): t for t in self.teams()}
        if name.lower() in lookup:
            return lookup[name.lower()]
        raise ValueError("Team not found. Please try again.")

    def head_to_head(self, a, b):
        a, b = self.find_team(a), self.find_team(b)
        if a == b:
            raise ValueError("Please choose two different teams.")
        m = self.df[((self.df["team1"] == a) & (self.df["team2"] == b)) |
                    ((self.df["team1"] == b) & (self.df["team2"] == a))]
        a_won, b_won = int((m["winner"] == a).sum()), int((m["winner"] == b).sum())
        return {"a": a, "b": b, "played": len(m), "a_won": a_won, "b_won": b_won,
                "no_result": len(m) - a_won - b_won}

    # ---------- chart data ----------
    def matches_per_season(self):
        return self.df.groupby("season").size()

    # ---------- 8. report ----------
    def summary_lines(self):
        t, ov = self.toss_analysis(), self.overview()
        lines = ["IPL MATCH ANALYZER - SUMMARY REPORT", "=" * 40,
                 f"Matches in dataset : {ov['rows']}", f"Seasons covered    : {ov['seasons']}",
                 "", "TEAM PERFORMANCE", self.team_performance().to_string(index=False),
                 "", "TOSS ANALYSIS", f"Matches with a winner : {t['total']}",
                 f"Toss winner won      : {t['won']}", f"Toss winner lost     : {t['lost']}",
                 f"Toss winner win %    : {t['pct']}%", "",
                 "TOP 10 PLAYER OF THE MATCH", self.top_players().to_string(index=False)]
        return lines

    def save_report(self, filename, folder="reports"):
        """Save the summary as .txt or .csv inside the reports folder. Returns the path."""
        name = os.path.basename(filename.strip())
        if not name:
            raise ValueError("File name cannot be empty.")
        if not name.lower().endswith((".txt", ".csv")):
            name += ".txt"
        os.makedirs(folder, exist_ok=True)
        path = os.path.join(folder, name)
        try:
            if name.lower().endswith(".csv"):
                self.team_performance().to_csv(path, index=False)
                t = self.toss_analysis()
                with open(path, "a", encoding="utf-8") as f:
                    f.write(f"\nToss winner win %,{t['pct']}\n\n")
                self.top_players().to_csv(path, mode="a", index=False)
            else:
                with open(path, "w", encoding="utf-8") as f:
                    f.write("\n".join(self.summary_lines()) + "\n")
        except OSError as exc:
            raise ValueError(f"Could not save the report: {exc}") from exc
        return path
