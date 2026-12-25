#!/bin/bash
# sysinfo.sh - Quick health report for the Pi

echo "==== System Info: $(hostname) ===="
echo "Time: $(date)"
echo "IP: $(hostname -I | awk '{print $1}')"
echo "Uptime: $(uptime -p)"
echo

echo "=== Health ==="
echo "CPU temp: $(vcgencmd measure_temp | cut -d= -f2)"
echo "Throttle: $(vcgencmd get_throttled | cut -d= -f2)"
echo

echo "=== Disk ==="
df -h / | tail -1 | awk '{print "Used: "$3" / "$2" ("$5")"}'
echo

echo "=== Memory ==="
free -h | awk '/Mem:/ {print "Used: "$3" / "$2}'
