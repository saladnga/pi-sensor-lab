import subprocess
from datetime import datetime
from flask import Flask

app = Flask(__name__)


def cpu_temp():
    out = subprocess.run(
        ["vcgencmd", "measure_temp"], capture_output=True, text=True
    ).stdout
    return out.strip().split("=")[1]


@app.route("/")
def home():
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return f"""
    <h1>Hello from Raspberry Pi</h1>
    <p>Time: {now}</p>
    <p>CPU temeperatures: {cpu_temp()}</p>
    """


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
