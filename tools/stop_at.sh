#!/bin/bash
# usage: stop_at.sh <UTC epoch>  -> creates /home/user/work/STOP_QUEUE at that time (queue2 stops at the next handoff)
while [ $(date +%s) -lt $1 ]; do sleep 30; done
touch /home/user/work/STOP_QUEUE; echo "$(date -u +%H:%M) STOP_QUEUE created" >> /home/user/work/autobackup.log
