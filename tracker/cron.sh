#!/usr/bin/env bash
#
# Learning Tracker Cron Jobs
#
# Install with:
#   crontab -e
#   # paste the lines below (adjust paths)
#
# Or run directly:
#   ./tracker/cron.sh install
#   ./tracker/cron.sh uninstall
#
# What it does:
#   1. At midnight: schedule the day's events
#   2. Every 15 minutes: trigger any events whose time has passed
#   3. At 21:30: reminder to write daily artifact (via notify-send or terminal bell)
#
# All times are local. Adjust to your timezone.

set -euo pipefail

REPO_DIR="$(cd "$(dirname "$0")/.." && pwd)"
PYTHON="${PYTHON:-python3}"
TRACKER="${PYTHON} -m tracker.cli"

CRON_SCHEDULE='# === Learning Tracker ===
# Schedule day at midnight
0 0 * * * cd REPO_DIR && PYTHON -m tracker.cli schedule-day >> tracker/cron.log 2>&1
# Trigger pending events every 15 minutes
*/15 * * * * cd REPO_DIR && PYTHON -m tracker.cli trigger >> tracker/cron.log 2>&1
# Evening reminder to write artifact
30 21 * * * cd REPO_DIR && echo "[$(date)] REMINDER: Write your daily artifact" >> tracker/cron.log 2>&1; notify-send "Learning Tracker" "Time to write your daily artifact" 2>/dev/null || true
# === End Learning Tracker ==='

case "${1:-}" in
    install)
        # Remove old entries, add new ones
        (crontab -l 2>/dev/null | sed '/=== Learning Tracker ===/,/=== End Learning Tracker ===/d'; \
         echo "$CRON_SCHEDULE" | sed "s|REPO_DIR|${REPO_DIR}|g" | sed "s|PYTHON|${PYTHON}|g") | crontab -
        echo "Cron jobs installed. Verify with: crontab -l"
        ;;
    uninstall)
        crontab -l 2>/dev/null | sed '/=== Learning Tracker ===/,/=== End Learning Tracker ===/d' | crontab -
        echo "Cron jobs removed."
        ;;
    run-schedule)
        cd "$REPO_DIR" && $TRACKER schedule-day
        ;;
    run-trigger)
        cd "$REPO_DIR" && $TRACKER trigger
        ;;
    status)
        cd "$REPO_DIR" && $TRACKER status
        ;;
    *)
        echo "Usage: $0 {install|uninstall|run-schedule|run-trigger|status}"
        echo ""
        echo "Or add to crontab manually:"
        echo "$CRON_SCHEDULE" | sed "s|REPO_DIR|${REPO_DIR}|g" | sed "s|PYTHON|${PYTHON}|g"
        ;;
esac
