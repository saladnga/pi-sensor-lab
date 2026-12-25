#!/bin/bash
# Append timestamp and CPU temp to a CSV log

# Folder containing the script
DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

LOG="${1:-$DIR/../data/cpu_temp.csv}"

TEMP=$(vcgencmd measure_temp | grep -o '[0-9.]*')
echo "$(date '+%Y-%m-%d %H:%M:%S'),$TEMP" >> "$LOG"
