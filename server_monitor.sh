#!/bin/bash

# ==============================================================================
# Server Guardian - Monitoring Script
# This script monitors CPU, RAM, Disk, Apache Status, and Network Connectivity.
# ==============================================================================

LOGFILE="server_log.txt"
TIMESTAMP=$(date "+%Y-%m-%d %H:%M:%S")

# Create log file if it doesn't exist
touch "$LOGFILE"

{
    echo "------------------------------------------------------------"
    echo "SERVER HEALTH CHECK - $TIMESTAMP"
    echo "------------------------------------------------------------"

    echo "[1] CPU LOAD (Uptime)"
    uptime
    echo ""

    echo "[2] MEMORY USAGE"
    free -h
    echo ""

    echo "[3] DISK USAGE"
    df -h | grep '^/dev/'
    echo ""

    echo "[4] SERVICE STATUS: Apache2"
    # Check if apache2 is even installed first to avoid errors
    if command -v systemctl >/dev/null 2>&1; then
        STATUS=$(systemctl is-active apache2 2>/dev/null)
        if [ "$STATUS" = "active" ]; then
            echo "SUCCESS: Apache2 is running."
        else
            echo "CRITICAL: Apache2 is $STATUS or not running!"
            echo "ALERT: Service failure detected at $TIMESTAMP" >> "$LOGFILE"
        fi
    else
        echo "WARNING: systemctl not found. Is this a Linux/Systemd environment?"
    fi
    echo ""

    echo "[5] NETWORK CONNECTIVITY"
    if ping -c 1 8.8.8.8 >/dev/null 2>&1; then
        echo "SUCCESS: Internet connectivity confirmed."
    else
        echo "CRITICAL: No internet access detected!"
    fi
    echo "------------------------------------------------------------"
    echo ""
} | tee -a "$LOGFILE"
