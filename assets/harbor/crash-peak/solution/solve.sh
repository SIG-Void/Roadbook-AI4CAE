#!/bin/sh
set -eu
mkdir -p /app/output
python3 /solution/peak.py /app/input > /app/output/peaks.json
