#!/bin/bash
# Every 10 minutes: copy new/changed notes (and later-stage outputs if present) into the data worktree and push.
cd /home/user/data-wt || exit 1
while true; do
  cp -u /home/user/notes/*.json notes/ 2>/dev/null
  [ -d /home/user/work/facts ] && mkdir -p work/facts && cp -u /home/user/work/facts/*.md work/facts/ 2>/dev/null
  mkdir -p work/agg && cp -u /home/user/work/agg/*.json work/agg/ 2>/dev/null
  [ -d /home/user/work/content ] && mkdir -p content && cp -ru /home/user/work/content/. content/ 2>/dev/null
  mkdir -p work/plan && cp -ru /home/user/work/plan/. work/plan/ 2>/dev/null; cp -u /home/user/tools/* tools/ 2>/dev/null; mkdir -p work/verify && cp -ru /home/user/work/verify/. work/verify/ 2>/dev/null; cp -u /home/user/work/run_state.md /home/user/work/pace.json /home/user/work/queue*.json work/ 2>/dev/null
  git add -A
  if ! git diff --cached --quiet; then
    n=$(ls content/pages 2>/dev/null | wc -l)
    git -c user.name="Claude" -c user.email="noreply@anthropic.com" commit -q -m "Auto-backup: ${n} pages written, intermediate data

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_0162q2rNzhvH1gMXcrY7McAe"
    for i in 1 2 3 4; do git push -q origin data 2>/dev/null && break; sleep $((2**i)); done
    echo "$(date +%H:%M) pushed ${n} notes" >> /home/user/work/autobackup.log
  fi
  sleep 600
done
