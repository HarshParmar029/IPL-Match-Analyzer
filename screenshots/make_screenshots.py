"""
tools/make_screenshots.py - creates ALL README screenshots for IPL Match Analyzer automatically.
Student: Harsh Parmar | Enrollment: 92500133012 | Course: PWP

One-time setup:   pip install flask pandas numpy matplotlib playwright pillow
                  playwright install chromium
Run (project folder):   python tools/make_screenshots.py
Output: screenshots/  (web pages from a real browser, charts from charts.py,
        CLI screens from the real main.py)
"""
import builtins, contextlib, io, os, shutil, subprocess, sys, time, urllib.request
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT); sys.path.insert(0, ROOT)
OUT = os.path.join(ROOT, "screenshots"); os.makedirs(OUT, exist_ok=True)
URL = "http://127.0.0.1:5000"

# ---------- 1. charts (the 3 required images) ----------
import matplotlib; matplotlib.use("Agg")
import charts
from analyzer import IPLAnalyzer
an = IPLAnalyzer(os.path.join("data", "matches.csv"))
tmp = os.path.join(OUT, "_tmp"); charts.make_all(an, tmp)
for src, dst in (("wins_bar.png", "team_wins_bar.png"), ("toss_pie.png", "toss_winner_pie.png"),
                 ("season_line.png", "matches_per_season_line.png")):
    shutil.move(os.path.join(tmp, src), os.path.join(OUT, dst)); print("saved", dst)
shutil.rmtree(tmp, ignore_errors=True)

# ---------- 2. web pages (real browser) ----------
from playwright.sync_api import sync_playwright
server = subprocess.Popen([sys.executable, "-c", "import app; app.app.run(debug=False)"], cwd=ROOT,
                          stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
try:
    for _ in range(60):
        try: urllib.request.urlopen(URL); break
        except Exception: time.sleep(0.5)
    venue = [v for v in an.venues() if "Wankhede" in v][0]
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1200, "height": 850})
        def shot(path, name, wait=0):
            pg.goto(URL + path); pg.wait_for_load_state("networkidle")
            pg.screenshot(path=os.path.join(OUT, name), full_page=True); print("saved", name)
        shot("/", "web_overview.png")
        shot("/teams", "_t.png"); shot("/toss", "_s.png")
        a, c = Image.open(f"{OUT}/_t.png"), Image.open(f"{OUT}/_s.png")
        w = max(a.width, c.width); both = Image.new("RGB", (w, a.height + c.height), "white")
        both.paste(a, (0, 0)); both.paste(c, (0, a.height)); both.save(f"{OUT}/web_teams_toss.png")
        os.remove(f"{OUT}/_t.png"); os.remove(f"{OUT}/_s.png"); print("saved web_teams_toss.png")
        shot("/venue?venue=" + venue.replace(" ", "+"), "web_venue.png")
        shot("/players", "web_players.png")
        shot("/head-to-head?a=Mumbai+Indians&b=Chennai+Super+Kings", "web_head_to_head.png")
        shot("/charts", "web_charts.png")
        shot("/report", "web_report.png")
        b.close()
finally:
    server.terminate()

# ---------- 3. CLI screens (real main.py output, terminal style) ----------
FONT = ImageFont.truetype("DejaVuSansMono.ttf", 16) if os.name != "nt" else ImageFont.truetype("consola.ttf", 16)

def run_cli(answers):
    import main as m
    it, buf = iter(answers), io.StringIO()
    def fake(prompt=""):
        a = next(it); buf.write(prompt + a + "\n"); return a
    real, builtins.input = builtins.input, fake
    try:
        with contextlib.redirect_stdout(buf): m.main()
    finally: builtins.input = real
    return buf.getvalue()

def render(text, name):
    lines = text.rstrip("\n").split("\n"); cw = FONT.getbbox("M")[2]; lh = 22
    w = max(max(len(l) for l in lines) * cw + 40, 760); h = len(lines) * lh + 80
    img = Image.new("RGB", (w, h), "#0c0c0c"); d = ImageDraw.Draw(img)
    d.rectangle([0, 0, w, 34], fill="#1f1f1f"); d.text((14, 8), "IPL Match Analyzer - Terminal", font=FONT, fill="#d0d0d0")
    for i, col in enumerate(("#ff5f56", "#ffbd2e", "#27c93f")): d.ellipse([w-90+i*26, 10, w-76+i*26, 24], fill=col)
    y = 48
    for l in lines:
        c = "#ffffff" if l.startswith(">>") else "#ffd866" if l.startswith("=") or l.startswith("Option") else "#ff6b6b" if "Error" in l or "Invalid" in l else "#cccccc"
        d.text((16, y), l, font=FONT, fill=c); y += lh
    img.save(os.path.join(OUT, name)); print("saved", name)

import main
render(run_cli(["1", "0"]), "cli_1_overview.png")
render(run_cli(["2", "0"]), "cli_2_teams.png")
render(run_cli(["3", "0"]), "cli_3_toss.png")
render(run_cli(["4", venue, "0"]), "cli_4_venue.png")
render(run_cli(["5", "0"]), "cli_5_players.png")
render(run_cli(["6", "Mumbai Indians", "Chennai Super Kings", "0"]), "cli_6_head_to_head.png")
render(run_cli(["abc", "9", "0"]), "cli_error_handling.png")
print("DONE")
