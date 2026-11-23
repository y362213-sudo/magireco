#!/bin/bash
# usage: budget_stop.sh <from UTC ISO> <budget M non-cache tokens>
# Every 5 min measure workflow-agent usage since <from>; when it reaches the budget, create STOP_QUEUE
# (queue2 then stops at the next handoff; no running agent is interrupted).
FROM=$1; B=$2
while true; do
  U=$(python3 /home/user/tools/usage_rate.py "$FROM" 2099-01-01 | sed -E 's/non-cache ([0-9.]+)M.*/\1/')
  echo "$(date -u +%m-%dT%H:%M) used ${U}M / ${B}M" > /home/user/work/budget_now.txt
  if python3 -c "import sys; sys.exit(0 if float('$U') >= float('$B') else 1)"; then
    touch /home/user/work/STOP_QUEUE; echo "$(date -u +%H:%M) budget reached ${U}M, STOP_QUEUE created" >> /home/user/work/autobackup.log; exit 0
  fi
  sleep 300
done
