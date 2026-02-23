#!/bin/bash

mkdir -p /var/app_data
mount -t tmpfs -o size=50M tmpfs /var/app_data 2>/dev/null

if [ $? -ne 0 ]; then
    echo "Warning: Could not mount isolated disk. Data might persist."
fi

echo "Starting Telemetry Daemon..."
python3 /app/telemetry_writer.py &

echo "Starting Log Rotator..."
python3 /app/log_rotator.py &

echo "Starting Main Application..."
sleep 2

while true; do
    echo "Alive: $(date)" > /var/app_data/heartbeat.txt
    if [ $? -ne 0 ]; then
        echo "[ERROR] Main application crash: No space left on device (/var/app_data)."
        echo "Please debug why the disk is full."
        sleep 5
    else
        sleep 2
    fi
done
