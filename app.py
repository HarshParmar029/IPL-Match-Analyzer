"""app.py - web version (Flask) of the IPL Match Analyzer.

Run:  python app.py   then open http://127.0.0.1:5000
"""
import os

import matplotlib
matplotlib.use("Agg")                      # draw charts without a window (needed for web)

from flask import Flask, flash, redirect, render_template, request, send_file, url_for

import charts
from analyzer import IPLAnalyzer

DATA_PATH = os.path.join("data", "matches.csv")
app = Flask(__name__)
app.secret_key = "ipl-analyzer-demo"

try:
    analyzer = IPLAnalyzer(DATA_PATH)
    load_error = None
except (FileNotFoundError, ValueError) as err:     # missing file / bad file
    analyzer, load_error = None, str(err)


@app.before_request
def check_data():
    """Show a friendly error page on every route if the dataset could not load."""
    if load_error and request.endpoint != "static":
        return render_template("error.html", message=load_error), 500


def table(df):
    return df.to_html(classes="data", index=False, border=0, float_format=lambda x: f"{x:.2f}")


@app.route("/")
def overview():
    ov = analyzer.overview()
    return render_template("overview.html", ov=ov, info=table(ov["info"]), head=table(ov["head"]))


@app.route("/teams")
def teams():
    return render_template("teams.html", perf=table(analyzer.team_performance()))


@app.route("/toss")
def toss():
    return render_template("toss.html", t=analyzer.toss_analysis())


@app.route("/venue")
def venue():
    name = request.args.get("venue", "").strip()
    result = None
    if name:
        try:
            result = analyzer.venue_analysis(name)
        except ValueError as err:
            flash(str(err), "error")
    return render_template("venue.html", venues=analyzer.venues(), selected=name, r=result,
                           all_venues=table(analyzer.venue_table(min_matches=10)))


@app.route("/players")
def players():
    return render_template("players.html", top=table(analyzer.top_players()))


@app.route("/head-to-head")
def head_to_head():
    a, b = request.args.get("a", ""), request.args.get("b", "")
    result = None
    if a or b:
        try:
            result = analyzer.head_to_head(a, b)
        except ValueError as err:
            flash(str(err), "error")
    return render_template("h2h.html", teams=analyzer.teams(), a=a, b=b, r=result)


@app.route("/charts")
def show_charts():
    charts.make_all(analyzer, os.path.join("static", "charts"))
    return render_template("charts.html", t=analyzer.toss_analysis(),
                           s=analyzer.matches_per_season(), perf=analyzer.team_performance())


@app.route("/report", methods=["GET", "POST"])
def report():
    saved = None
    if request.method == "POST":
        try:
            saved = analyzer.save_report(request.form.get("filename", ""))
            flash(f"Report saved to {saved}", "ok")
        except ValueError as err:
            flash(str(err), "error")
    return render_template("report.html", text="\n".join(analyzer.summary_lines()), saved=saved)


@app.route("/report/download")
def download():
    path = analyzer.save_report("summary.txt")
    return send_file(os.path.abspath(path), as_attachment=True)


@app.errorhandler(404)
def not_found(_):
    return render_template("error.html", message="Page not found."), 404


if __name__ == "__main__":
    app.run(debug=True)
