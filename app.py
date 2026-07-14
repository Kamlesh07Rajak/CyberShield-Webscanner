from flask import Flask, render_template, request
from scanner import start_scan
from database import create_table, save_scan, get_history
import time

app = Flask(__name__)

create_table()


def calculate_score(high, medium, low):
    score = 100
    score -= high * 25
    score -= medium * 10
    score -= low * 5

    if score < 0:
        score = 0

    return score


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/scan", methods=["POST"])
def scan():

    url = request.form["url"]

    if not url.startswith(("http://", "https://")):
        url = "https://" + url

    start = time.time()

    result = start_scan(url)

    end = time.time()

    scan_time = round(end - start, 2)

    score = calculate_score(
        result["high"],
        result["medium"],
        result["low"]
    )

    save_scan(
        url,
        result["high"],
        result["medium"],
        result["low"],
        result["info"]
    )

    return render_template(
        "dashboard.html",
        result=result,
        score=score,
        scan_time=scan_time
    )


@app.route("/history")
def history():

    scans = get_history()

    return render_template(
        "history.html",
        scans=scans
    )


if __name__ == "__main__":
    app.run(debug=True)