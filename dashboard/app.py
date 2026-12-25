import csv
import shutil
import subprocess
from collections import deque
from datetime import datetime
from pathlib import Path
from flask import Flask, jsonify, render_template

LOG_FILE = Path(__file__).resolve().parent.parent / "data" / "ntc_log.csv"

app = Flask(__name__)


# 1. System health
def vcgencmd(arg):
    out = subprocess.run(["vcgencmd", arg], capture_output=True, text=True).stdout
    return out.strip().split("=")[1]


def cpu_temp():
    return vcgencmd("measure_temp")


def memory_used_pct():
    out = subprocess.run(["free", "-m"], capture_output=True, text=True).stdout
    mem = out.splitlines()[1].split()
    total, available = int(mem[1]), int(mem[1])
    return round(100 * (total - available) / total, 1)


# 2. Sensor data
def read_last(n=300):
    """Return the last n readings from the CSV log."""
    if not LOG_FILE.exists():
        return []
    with LOG_FILE.open() as f:
        rows = deque(csv.DictReader(f), maxlen=n)
    return [{"t": r["timestamp"], "temp": float(r["temp_c"])} for r in rows]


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


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
