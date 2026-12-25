# Raspberry Pi Setup

## Hardware
- Raspberry Pi 3 B+
- 32 GB microSD

## Steps
1. Flashed Raspberry Pi OS (64-bit) with Raspberry Pi Imager
2. Enabled SSH and Wi-Fi in OS customisation
3. Connected headless via SSH

## Issues
- Found the Pi with: arp -a | grep -i b8:27:eb

## Measurements
- 5V pin: 5.15 V
- 3.3V pin: 3.27 V

## System check

# Network
hostname -I			 # Pi's current IP
arps -a | grep -i b8:27:eb 	 # (run on Mac) find the Pi when SSH fails

# Health
vcgencmd measure_temp		 # CPU temperature (ideally under ~60°C)
vcgencmd get_throttled		 # 0x0 = fine; nonzero = undervoltage or overheating happened
df -h / 			 # Free space on the SD card
free -h				 # RAM usage

# Logs
dmesg | grep -i usb		 # Are USB devices detected
journalctl -b | grep -i wlan | tail -5   # Wi-Fi errors since last boot

# Processes
ps aux | grep -v grep | grep python      # Which Python scripts are running

## I2C / ADS1115
- I2C enabled via raspi-config
- ADS1115 detected at 0x48 (i2cdetect -y 1)
- Wiring: VDD→3.3V (pin 1), GND→pin 14, SCL→pin 5, SDA→pin 3, ADDR→GND

## Security
- SSH: key-only login (PasswordAuthentication no), root login disabled
- Config: /etc/ssh/sshd_config.d/00-hardening.conf
- Firewall (ufw): deny incoming by default
  - 22/tcp: SSH (rate-limited)
  - 5000/tcp: dashboard, LAN only (192.168.1.0/24)
- Dashboard: HTTP Basic Auth on all routes; password stored as a scrypt hash in .env (not committed)