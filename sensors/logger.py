import csv
import sys
import time
from datetime import datetime
from pathlib import Path
import json

from gpiozero import LED
from ntc_temp import VCC, chan, ntc_resistance, temperature_c

sys.path.append(str(Path(__file__).resolve().parent.parent / "dashboard"))
from detector import BaselineDetector

# data/ folder next to sensors/ (works from any directory)
LOG_FILE = Path(__file__).resolve().parent.parent / "data" / "ntc_alert.csv"
CONTROL_FILE = Path(__file__).resolve().parent.parent / "data" / "control.json"
INTERVAL = 1  # seconds between readings


def is_muted():
    try:
        return json.loads(CONTROL_FILE.read_text()).get("muted", False)
    except (FileNotFoundError, json.JSONDecodeError):
        return False


def main():
    new_file = not LOG_FILE.exists()
    with LOG_FILE.open("a", newline="") as f:
        writer = csv.writer(f)
        if new_file:
            writer.writerow(
                [
                    "timestamp",
                    "voltage_v",
                    "resistance_ohm",
                    "temp_c",
                    "baseline_c",
                    "alert",
                ]
            )

        print(f"Logging to {LOG_FILE}. Ctrl+C to stop.")
        try:
            detector = BaselineDetector(window=60, threshold=2.0)
            led = LED(17)
            while True:
                v = chan.voltage
                if 0 < v < VCC:
                    r = ntc_resistance(v)
                    t = temperature_c(r)
                    baseline, alert = detector.update(t)
                    led.on() if alert and not is_muted() else led.off()
                    row = [
                        datetime.now().isoformat(timespec="seconds"),
                        f"{v:.4f}",
                        f"{r:.0f}",
                        f"{t:.2f}",
                        f"{'' if baseline is None else f'{baseline:.2f}'}",
                        int(alert),
                    ]
                    writer.writerow(row)
                    f.flush()
                    print(", ".join(str(x) for x in row))
                else:
                    print(f"Skipped bad reading: {v:.3f} V")
                time.sleep(INTERVAL)
        except KeyboardInterrupt:
            print("\nStopped.")


if __name__ == "__main__":
    main()
