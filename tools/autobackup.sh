#!/bin/bash
# Every 10 minutes: copy new/changed notes (and later-stage outputs if present) into the data worktree and push.
cd /home/user/data-wt || exit 1
while true; do
  cp -u /home/user/notes/*.json notes/ 2>/dev/null
  [ -d /home/user/work/facts ] && mkdir -p work/facts && cp -u /home/user/work/facts/*.md work/facts/ 2>/dev/null
  for f in keymap.json entities_draft.json char_registry.json units.json apps.json; do [ -f /home/user/work/agg/$f ] && cp -u /home/user/work/agg/$f work/; done
  [ -d /home/user/magireco/site/content ] && mkdir -p content && cp -ru /home/user/magireco/site/content/. content/ 2>/dev/null
  git add -A
  if ! git diff --cached --quiet; then
    n=$(ls notes | wc -l)
    git -c user.name="Claude" -c user.email="noreply@anthropic.com" commit -q -m "Auto-backup: ${n}/186 notes and intermediate data

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_0162q2rLTSB5tfqukFKvq97K"
    for i in 1 2 3 4; do git push -q origin data 2>/dev/null && break; sleep $((2**i)); done
    echo "$(date +%H:%M) pushed ${n} notes" >> /home/user/work/autobackup.log
  fi
  sleep 600
done
