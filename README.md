<p align="center">
  <img src="dashboard/static/demo-gif.gif" alt="Demo">
</p>

# Raspberry Pi Temperature Monitor

Temperature monitoring on a Raspberry Pi 3 B+: an NTC thermistor is read through an ADS1115 ADC, logged to CSV, checked against a moving baseline, and shown on a password-protected live dashboard that can mute the alert LED.

<p align="center">
  <img src="dashboard/static/desktop-below-temp.png" alt="Dashboard in normal state">
</p>

```mermaid
flowchart LR
    NTC["NTC + 10k divider"] -->|analog| ADC["ADS1115"]
    ADC -->|I2C| LOG["logger.py<br/>V → R → °C"]
    LOG <--> DET["detector.py<br/>moving baseline"]
    LOG -->|alert| LED["LED GPIO17"]
    LOG --> CSV[("ntc_alert.csv")]
    CSV --> APP["app.py<br/>Flask + login"]
    APP -->|mute| CTRL[("control.json")]
    CTRL --> LOG
    APP <-->|:5000| UI["Browser<br/>chart, alert, health"]
```

## Hardware required

| Part | Qty | Purpose |
|---|---|---|
| Raspberry Pi 3 B+ | 1 | Runs logger, detector, and dashboard |
| microSD card (16–32 GB) | 1 | Raspberry Pi OS (64-bit) |
| 5 V / 2.5 A micro-USB power supply | 1 | Stable power for the Pi |
| ADS1115 16-bit ADC module | 1 | Reads analog voltages over I2C (the Pi has no analog inputs) |
| NTC thermistor, 10 kΩ at 25 °C | 1 | Temperature sensor |
| Resistor, 10 kΩ | 1 | Voltage divider with the NTC |
| Resistor, 330 Ω | 1 | Current limit for the LED |
| Trimmer potentiometer | 1 | Adjustable test voltage on A0 |
| LED (red) | 1 | Alert output |
| Push button (tactile switch) | 1 | Digital input test |
| Breadboard (830-point) | 1 | Circuit assembly |
| Dupont wires, male-to-female | ~10 | Pi header to breadboard |
| Jumper wires, male-to-male | ~5 | Breadboard connections |
| Digital multimeter | 1 | Verifying voltages and resistances |

## Wiring

| Function | Connection |
|---|---|
| ADS1115 | VDD → pin 1 (3.3 V), GND → pin 14, SCL → pin 5, SDA → pin 3, ADDR → GND |
| NTC divider | 3.3 V → 10 kΩ → node → NTC → GND; node → A1 |
| Potentiometer | Outer legs → 3.3 V / GND, wiper → A0 |
| Alert LED | GPIO17 (pin 11) → 330 Ω → LED → GND |
| Button | GPIO27 (pin 13) → button → GND (internal pull-up) |

Use 3.3 V for the ADS1115, not 5 V. Shut down the Pi before rewiring.

## Project structure

| Folder | Contents |
|---|---|
| `scripts/` | Utilities: Pi health report, CPU temperature cron logger, password hash generator |
| `gpio/` | GPIO basics: LED blink, button-controlled LED |
| `sensors/` | ADS1115 readers, NTC voltage → temperature conversion, CSV logger with anomaly detection |
| `dashboard/` | Flask web app and the moving-baseline detector |
| `dashboard/templates/` | Dashboard HTML |
| `dashboard/static/` | Static web assets: CSS, JS, images, GIFs |
| `docs/` | Setup notes and multimeter verification tables |
| `data/` | CSV logs and LED mute state (not committed) |

## Setup

```
sudo raspi-config                  # Interface Options → I2C → Yes
sudo apt install -y python3-flask i2c-tools
i2cdetect -y 1                     # expect 48

git clone <repo-url>
cd <repo-folder>
python3 -m venv --system-site-packages .venv
source .venv/bin/activate
pip install -r requirements.txt

cp .env.example .env
python3 scripts/hash_password.py   # paste output into .env, set DASH_USER
```

## Usage

```
# Terminal 1: read sensor, log, detect, drive LED
python3 sensors/logger.py

# Terminal 2: dashboard
python3 dashboard/app.py
```

Open `http://<hostname>.lan:5000` and log in. Warm the NTC: past the threshold the LED lights and the dashboard shows an alert. **Mute LED** silences the LED while the alert stays visible.

<p align="center">
  <img src="dashboard/static/desktop-above-temp.png" alt="Dashboard showing an alert above baseline">
</p>

The dashboard also works on a phone on the same network:

<p align="center">
  <img src="dashboard/static/mobile.PNG" alt="Dashboard on mobile" width="300">
</p>

| Script | Purpose |
|---|---|
| `scripts/sysinfo.sh` | Pi health report |
| `gpio/blink.py`, `gpio/button_led.py` | GPIO basics |
| `sensors/read_adc.py` | Raw ADC reading on A0 |
| `sensors/ntc_temp.py` | Live temperature on A1 |

API (Basic Auth): `/api/history`, `/api/system`, `/api/control`.

## Security

- SSH key-only, root login disabled
- ufw: deny inbound; SSH rate-limited; port 5000 LAN only
- Dashboard: Basic Auth, scrypt hash in `.env` (not committed)

## Verification

| Check | Software | Multimeter |
|---|---|---|
| ADS1115 A0 (high) | 3.294 V | 3.27 V |
| NTC node voltage | 1.583 V | 1.58 V |
| NTC temperature | 26.7 °C | room ≈ 26 °C |

Details in [`docs/measurements.md`](docs/measurements.md).