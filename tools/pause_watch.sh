#!/bin/bash
# Wait until $1 (UTC HH:MM), then until the queue starts a new agent (previous one finished), or until $2 (UTC HH:MM) at the latest.
J=$3
until [ "$(date -u +%H:%M)" \> "$1" ] || [ "$(date -u +%H:%M)" == "$1" ]; do sleep 30; done
n=$(grep -c '"type":"started"' $J)
while [ "$(grep -c '"type":"started"' $J)" -le "$n" ]; do
  [ "$(date -u +%H:%M)" \> "$2" ] && { echo "deadline reached, agent still running"; exit 0; }
  sleep 10
done
echo "new agent started at $(date -u +%H:%M:%S) UTC: $(grep -o '"label":"[^"]*"' $J | tail -1)"
