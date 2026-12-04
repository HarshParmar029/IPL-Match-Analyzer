<div align="center">

<img src="https://img.shields.io/badge/PROJECT-IPL%20MATCH%20ANALYZER-0F172A?style=for-the-badge" alt="Project Badge"/>
<img src="https://img.shields.io/badge/SUBMISSION-92500133012__Harsh%20Parmar__PWP__ICT%203sem-D97706?style=for-the-badge" alt="Submission Badge"/>

# 🏏 IPL Match Analyzer (2008 – 2024)
### *Does Winning the Toss Really Win You the Match?*

**A Dual-Interface Data Analytics & Visualization Application (Flask Web App + Menu-Driven CLI)**

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-Web%20Dashboard-1E293B?style=flat-square&logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![Pandas](https://img.shields.io/badge/Pandas-Data%20Wrangling-150458?style=flat-square&logo=pandas&logoColor=white)](https://pandas.pydata.org/)
[![NumPy](https://img.shields.io/badge/NumPy-Analytics-013243?style=flat-square&logo=numpy&logoColor=white)](https://numpy.org/)
[![Matplotlib](https://img.shields.io/badge/Matplotlib-Data%20Visualization-11557C?style=flat-square)](https://matplotlib.org/)

---

| 👤 Student Name | 🆔 Enrollment No. | 🎓 Program & Semester | 📚 Course | 👩‍🏫 Submitted To |
| :---: | :---: | :---: | :---: | :---: |
| **Harsh Parmar** | `92500133012` | B.Tech ICT — Semester 3 | Python Web Programming (PWP) | Prof. Kawal Preet Kaur |

**Submission ID:** `92500133012_Harsh Parmar_PWP_ICT 3sem`

</div>


## 📌 Table of Contents
1. [Problem Statement & Project Overview](#-1-problem-statement--project-overview)
2. [Key Highlights & Dual-Interface Design](#-2-key-highlights--dual-interface-design)
3. [Dataset Details & Data Cleaning Pipeline](#-3-dataset-details--data-cleaning-pipeline)
4. [Functional & Technical Requirements Coverage](#-4-functional--technical-requirements-coverage)
5. [Project Directory & Module Architecture](#-5-project-directory--module-architecture)
6. [Web Application & CLI Screenshots](#-6-web-application--cli-screenshots)
7. [Required Charts & Statistical Explanations](#-7-required-charts--statistical-explanations)
8. [Key Analytical Findings & Conclusion](#-8-key-analytical-findings--conclusion)

---

## 🎯 1. Problem Statement & Project Overview

Before every Indian Premier League (IPL) cricket match, the captain who wins the coin toss decides whether to **bat first** or **field first**. A widespread belief in cricket is that winning the toss strongly influences the final outcome of the match.

**IPL Match Analyzer** is an end-to-end data analytics and visualization application developed in Python to test this hypothesis using **17 seasons of historical IPL data (2008 – 2024)**. Beyond evaluating toss impact, the system delivers comprehensive insights into franchise dominance, venue batting/fielding trends, top individual performers, head-to-head rivalries, automated chart generation, and downloadable summary reports.

---

## ✨ 2. Key Highlights & Dual-Interface Design

To make the submission comprehensive, user-friendly, and aligned with all academic rubrics, the project provides **two complete interfaces** powered by a single modular backend (`analyzer.py`):

| Interface | Entry File | Description |
| :--- | :--- | :--- |
| **Interactive Web Application** | `app.py` | A modern, multi-page Flask web dashboard featuring sidebar navigation across all 8 analytical modules, interactive dropdown filters, data tables, live chart rendering, and one-click report downloads. |
| **Menu-Driven CLI Application** | `main.py` | A continuous console menu (`1` to `8`, exiting cleanly on `0`) with strict input validation, formatted tabular outputs, and exception handling. |

---

## 📊 3. Dataset Details & Data Cleaning Pipeline

- **Source:** Kaggle — *IPL Complete Dataset (`matches.csv`)*
- **Total Records:** **1,095 Matches**
- **Total Features:** **20 Columns**
- **Seasons Covered:** **2008 – 2024**

### 📋 Schema & Missing Value Inspection

| Column Name | Data Type | Missing Values | Role in Analysis |
| :--- | :---: | :---: | :--- |
| `id` | `int64` | `0` | Unique match identifier |
| `season` | `int64` *(cleaned)* | `0` | IPL season year (`2008` – `2024`) |
| `city` | `str` | `51` | Host city (missing values filled as `"Unknown"`) |
| `date` | `str` | `0` | Match date |
| `match_type` | `str` | `0` | League stage vs. Qualifier / Eliminator / Final |
| `player_of_match` | `str` | `5` | Award recipient (missing entries handled safely) |
| `venue` | `str` | `0` | Standardized stadium name |
| `team1`, `team2` | `str` | `0` | Competing franchises (standardized across rebrands) |
| `toss_winner` | `str` | `0` | Franchise winning the coin toss |
| `toss_decision` | `str` | `0` | Choice made at toss (`bat` or `field`) |
| `winner` | `str` | `0` | Match winner (`No Result` excluded from win %) |
| `result`, `result_margin` | `str` / `float` | — | Victory type (`runs`, `wickets`, `tie`, `no result`) & margin |
| `target_runs`, `target_overs` | `float` | — | Second-innings chase target details |
| `super_over`, `method` | `str` | — | Super Over & DLS method indicators |
| `umpire1`, `umpire2` | `str` | — | On-field match officials |

### 🧹 Data Cleaning & Standardization Steps Performed
1. **Historical Franchise Consolidation:** Merged renamed teams so long-term records stay accurate:
   - *Delhi Daredevils* $\rightarrow$ **Delhi Capitals**
   - *Kings XI Punjab* $\rightarrow$ **Punjab Kings**
   - *Royal Challengers Bangalore* $\rightarrow$ **Royal Challengers Bengaluru**
   - *Deccan Chargers* $\rightarrow$ **Sunrisers Hyderabad**
   - *Rising Pune Supergiant* $\rightarrow$ **Rising Pune Supergiants**
2. **Venue Name Normalization:** Unified duplicate stadium entries caused by city suffixes or punctuation differences (e.g., *Wankhede Stadium, Mumbai* $\rightarrow$ **Wankhede Stadium**, *Feroz Shah Kotla* $\rightarrow$ **Arun Jaitley Stadium**, *M Chinnaswamy Stadium / M.Chinnaswamy Stadium* $\rightarrow$ **M. Chinnaswamy Stadium**).
3. **Consistent Season Formatting:** Converted multi-year season strings (such as `2007/08` or `2020/21`) into standardized integer years (`2008`, `2021`).
4. **No-Result & Missing Value Handling:** Preserved abandoned/no-result matches in the total match count (`1,095`) while excluding them from win-percentage denominators so team and toss win rates remain mathematically accurate.

---

## ✅ 4. Functional & Technical Requirements Coverage

### Functional Modules (Options 1 – 8)
- **1. Dataset Overview:** Displays total matches (`1,095`), column count (`20`), season span (`2008 – 2024`), column data types, missing value counts, first 5 rows preview, and cleaning summary.
- **2. Team Performance:** Ranks all IPL franchises by matches played, matches won, win percentage (excluding `No Result` matches), and largest win margins.
- **3. Toss Analysis:** Computes how often the toss-winning team wins the match, comparing `bat` vs. `field` toss decisions.
- **4. Venue Analysis:** Evaluates any selected stadium to compare matches won **batting first** vs. **fielding first** alongside top-performing teams at that venue.
- **5. Top Player of the Match Winners:** Displays the Top 10 (or custom Top *N*) players ranked by *Player of the Match* awards.
- **6. Head-to-Head Record:** Accepts two distinct teams and calculates total matches played, wins for each side, and `No Result` encounters.
- **7. Charts Visualization:** Generates and displays all three required Matplotlib charts with clear titles and axis labels.
- **8. Save Report:** Exports a formatted analytical summary to `.txt` or `.csv` inside the `reports/` folder.

### Technical Architecture Checklist
- **Continuous Menu Loop:** Runs interactively until option `0` (`Exit`) is chosen.
- **OOP & User-Defined Modules:** Core data pipeline encapsulated inside the `IPLAnalyzer` class (`analyzer.py`) and chart generation inside `charts.py`.
- **Core Python Data Structures:** Extensive use of **lists**, **tuples**, and **dictionaries** alongside **Pandas** and **NumPy**.
- **Comprehensive Exception Handling:** Custom `IPLAnalyzerError` and `try-except` blocks guard against missing CSV files, invalid menu options, non-numeric inputs, identical team selections, and unknown team/venue queries.
- **File Handling:** Automated export of summary reports (`.txt` / `.csv`) and high-resolution chart images (`.png`).

---

## 🗂️ 5. Project Directory & Module Architecture

```text
ipl-match-analyzer/
├── app.py                  # Flask web server with 8 interactive analytical routes
├── main.py                 # Menu-driven CLI interface (options 0–8)
├── analyzer.py             # User-defined IPLAnalyzer class & data cleaning/analysis logic
├── charts.py               # Matplotlib visualization generator (Bar, Pie, Line charts)
├── requirements.txt        # Python dependencies (pandas, numpy, matplotlib, flask)
├── README.md               # Complete project documentation & chart analysis
├── data/
│   └── matches.csv         # Kaggle IPL dataset (1,095 matches, 2008–2024)
├── static/
│   ├── style.css           # Clean, responsive dashboard stylesheet
│   └── charts/             # Generated PNG visualizations served to the web UI
├── screenshots/            # Project & chart screenshots for GitHub documentation
├── reports/                # Saved .txt and .csv analytical reports
└── templates/              # Jinja2 HTML templates (overview, teams, toss, venue, players, h2h, charts, report, error)
```

---

## 🖥️ 6. Web Application & CLI Screenshots

> **Note for GitHub Upload:** Place your captured screenshots inside the `screenshots/` folder using the filenames below so they render automatically on GitHub.

### Web Dashboard — Dataset Overview
![Dataset Overview](screenshots/web_overview.png)

### Web Dashboard — Team Performance & Toss Analysis
![Team Performance](screenshots/web_teams_toss.png)

---

## 📈 7. Required Charts & Statistical Explanations

All visualizations are generated automatically via `charts.py` using **Matplotlib**, saved at high DPI in `static/charts/`, and displayed under **Option 7 (Charts)**.

---

### 📊 Chart 1: Bar Chart — Total Wins by Each Team
![Wins by Each Team](screenshots/team_wins_bar.png)

- **Chart Specification:**
  - **Type:** Bar Chart
  - **Title:** *Total Wins by Each Team*
  - **X-Axis Label:** *Team* (or *Number of Wins* in horizontal layout)
  - **Y-Axis Label:** *Number of Wins* (or *Team*)
- **What It Shows:** Compares cumulative IPL match victories across every franchise from **2008 to 2024** after merging historical team rebrands.
- **Analytical Explanation:**
  - Established franchises that have participated in every edition since 2008—led by **Mumbai Indians**, **Chennai Super Kings**, and **Kolkata Knight Riders**—dominate the all-time win leaderboard.
  - Mid-table consistency is visible among **Royal Challengers Bengaluru**, **Delhi Capitals**, **Sunrisers Hyderabad**, **Rajasthan Royals**, and **Punjab Kings**.
  - Newer franchises introduced in 2022 (**Gujarat Titans** and **Lucknow Super Giants**) have lower cumulative win totals simply because they have competed in fewer seasons, despite strong per-season win percentages.

---

### 🥧 Chart 2: Pie Chart — Whether the Toss Winner Won or Lost the Match
![Toss Winner Match Outcome](screenshots/toss_winner_pie.png)

- **Chart Specification:**
  - **Type:** Pie Chart
  - **Title:** *Did the Toss Winner Win the Match?*
  - **Segments:** *Toss Winner Won Match (%)* vs. *Toss Winner Lost Match (%)*
- **What It Shows:** Illustrates the exact proportion of decisive IPL matches won versus lost by the team that won the pre-match coin toss.
- **Analytical Explanation:**
  - Across **1,095 matches (2008–2024)**, the outcome split hovers very close to **50% – 50%** (approximately **~51% won by the toss winner** vs. **~49% lost by the toss winner**).
  - This directly answers the core problem statement: **winning the toss does not guarantee winning the match**. While captains strongly favor fielding first in evening matches due to dew conditions, disciplined bowling, batting depth, and fielding execution ultimately determine the winner.

---

### 📉 Chart 3: Line Chart — Matches Played in Each Season
![Matches Played Per Season](screenshots/matches_per_season_line.png)

- **Chart Specification:**
  - **Type:** Line Chart
  - **Title:** *IPL Matches Played per Season*
  - **X-Axis Label:** *Season (Year)*
  - **Y-Axis Label:** *Number of Matches*
- **What It Shows:** Tracks the year-by-year volume of IPL matches played across all 17 seasons from **2008 to 2024**.
- **Analytical Explanation:**
  - **2008 – 2010:** Standard 8-team format featuring **58 to 60 matches** per season.
  - **2011 – 2013:** Temporary expansion to 9–10 franchises caused a sharp upward spike to **73 – 76 matches** per season.
  - **2014 – 2021:** Returned to a stable 8-team structure of **60 matches** per season.
  - **2022 – 2024:** Permanent expansion to 10 teams established a consistent baseline of **74 matches** per season.

---

## 🧠 8. Key Analytical Findings & Conclusion

1. **Toss Impact Is Marginal (~51%):** Winning the toss yields roughly a 1–2% statistical edge over a coin flip, disproving the myth that toss outcomes decide IPL matches.
2. **Chasing Advantage at Dew-Heavy Venues:** Venue-level analysis reveals that stadiums such as *Wankhede Stadium (Mumbai)*, *M. Chinnaswamy Stadium (Bengaluru)*, and *Eden Gardens (Kolkata)* favor teams fielding first, whereas slower surfaces like *MA Chidambaram Stadium (Chennai)* reward teams setting a strong first-innings total.
3. **Long-Term Franchise Consistency:** Standardizing historical team names and venue spellings is critical in sports analytics—without normalization, franchise records split artificially across rebrands.
4. **Conclusion:** Data-driven evidence across **1,095 IPL matches (2008–2024)** confirms that squad balance, venue adaptability, and in-game execution matter far more than winning the coin toss.
