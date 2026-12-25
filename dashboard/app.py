import csv
import shutil
import subprocess
from collections import deque
from datetime import datetime
from pathlib import Path
import json
import os
from dotenv import load_dotenv
from flask import Flask, jsonify, render_template, request, Response
from werkzeug.security import check_password_hash

LOG_FILE = Path(__file__).resolve().parent.parent / "data" / "ntc_alert.csv"
CONTROL_FILE = Path(__file__).resolve().parent.parent / "data" / "control.json"

app = Flask(__name__)
load_dotenv(Path(__file__).resolve().parent.parent / ".env")
DASH_USER = os.environ["DASH_USER"]
DASH_PASS_HASH = os.environ["DASH_PASS_HASH"]


@app.before_request
def require_login():
    auth = request.authorization
    if (
        not auth
        or auth.username != DASH_USER
        or not check_password_hash(DASH_PASS_HASH, auth.password)
    ):
        return Response(
            "Login required", 401, {"WWW-Authenticate": 'Basic realm="vupi"'}
        )


# 1. System health
def vcgencmd(arg):
    out = subprocess.run(["vcgencmd", arg], capture_output=True, text=True).stdout
    return out.strip().split("=")[1]


def cpu_temp():
    return vcgencmd("measure_temp")


def memory_used_pct():
    out = subprocess.run(["free", "-m"], capture_output=True, text=True).stdout
    mem = out.splitlines()[1].split()
    total, available = int(mem[1]), int(mem[6])
    return round(100 * (total - available) / total, 1)


# 2. Sensor data
def read_last(n=300):
    """Return the last n readings from the CSV log."""
    if not LOG_FILE.exists():
        return []
    with LOG_FILE.open() as f:
        rows = deque(csv.DictReader(f), maxlen=n)
    return [
        {
            "t": r["timestamp"],
            "temp": float(r["temp_c"]),
            "baseline": float(r["baseline_c"]) if r["baseline_c"] else None,
            "alert": r["alert"] == "1",
        }
        for r in rows
    ]


@app.route("/")
def home():
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return render_template("index.html", now=now)


@app.route("/api/history")
def history():
    return jsonify(read_last())


@app.route("/api/system")
def system():
    disk = shutil.disk_usage("/")
    return jsonify(
        {
            "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "cpu_temp": cpu_temp(),
            "throttled": vcgencmd("get_throttled"),
            "disk_used_pct": round(100 * disk.used / disk.total, 1),
            "mem_used_pct": memory_used_pct(),
        }
    )


def read_control():
    try:
        return json.loads(CONTROL_FILE.read_text())
    except (FileNotFoundError, json.JSONDecodeError):
        return {"muted": False}


@app.route("/api/control", methods=["GET", "POST"])
def control():
    if request.method == "POST":
        state = {"muted": bool(request.json.get("muted"))}
        CONTROL_FILE.write_text(json.dumps(state))
        return jsonify(state)
    return jsonify(read_control())


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
