#!/bin/bash
# usage: window_guard.sh <window start UTC ISO> <window end UTC ISO> <limit M>
# If agent usage inside the current 5h window reaches the limit before the window ends, create STOP_QUEUE (queue stops at a handoff).
S=$1; E=$2; L=$3
while [ "$(date -u +%Y-%m-%dT%H:%M)" \< "$E" ]; do
  U=$(python3 /home/user/tools/usage_rate.py "$S" "$E" | sed -E 's/non-cache ([0-9.]+)M.*/\1/')
  echo "$(date -u +%m-%dT%H:%M) window used ${U}M / ${L}M (window $S..$E)" > /home/user/work/window_now.txt
  if python3 -c "import sys; sys.exit(0 if float('$U') >= float('$L') else 1)"; then
    touch /home/user/work/STOP_QUEUE; echo "$(date -u +%H:%M) window limit ${U}M, STOP_QUEUE created" >> /home/user/work/autobackup.log; exit 0
  fi
  sleep 300
done
