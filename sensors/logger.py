import csv
import time
from datetime import datetime
from pathlib import Path

from ntc_temp import VCC, chan, ntc_resistance, temperature_c

# data/ folder next to sensors/ (works from any directory)
LOG_FILE = Path(__file__).resolve().parent.parent / "data" / "ntc_log.csv"
INTERVAL = 1 # seconds between readings

def main():
    new_file = not LOG_FILE.exists()
    with LOG_FILE.open("a", newline="") as f:
        writer = csv.writer(f)
        if new_file:
            writer.writerow(["timestamp", "voltage_v", "resistance_ohm", "temp_c"])
        
        print(f"Logging to {LOG_FILE}. Ctrl+C to stop.")
        try:
            while True:
                v = chan.voltage
                if 0 < v < VCC:
                    r = ntc_resistance(v)
                    t = temperature_c(r)
                    row = [datetime.now().isoformat(timespec="seconds"), f"{v:.4f}", f"{r:.0f}", f"{t:.2f}"]
                    writer.writerow(row)
                    f.flush()
                    print(", ".join(row))
                else:
                    print(f"Skipped bad reading: {v:.3f} V")
                time.sleep(INTERVAL)
        except KeyboardInterrupt:
            print("\nStopped.")

if __name__ == "__main__":
    main()
        