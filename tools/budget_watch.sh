#!/bin/bash
# Wait until pace.py prints STOP (budget reached), then until the queue starts a new agent (previous finished), then exit.
J=$1
until python3 /home/user/tools/pace.py 2>/dev/null | grep -q '^STOP'; do sleep 120; done
echo "budget reached at $(date -u +%H:%M) UTC: $(python3 /home/user/tools/pace.py 2>/dev/null | head -1)"
n=$(grep -c '"type":"started"' $J)
while [ "$(grep -c '"type":"started"' $J)" -le "$n" ]; do
  grep -q '"type":"\(completed\|failed\)"' $J && { echo "workflow ended"; exit 0; }
  sleep 10
done
echo "new agent started at $(date -u +%H:%M:%S) UTC: $(grep -o '"label":"[^"]*"' $J | tail -1) -> stop the queue now"
