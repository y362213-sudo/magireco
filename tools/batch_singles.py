#!/usr/bin/env python3
"""Group unfinished single-mode characters into queue items: digests >= 60KB alone, smaller ones 2–3 per agent (total <= 120KB).
Usage: batch_singles.py [--mode single|variant]  -> prints {"items":[...]} for queue_workflow.js"""
import json, subprocess, os, sys
mode = sys.argv[sys.argv.index('--mode') + 1] if '--mode' in sys.argv else 'single'
chars = json.loads(subprocess.run(['python3', '/home/user/tools/char_lanes.py', '1', '--mode', mode], capture_output=True, text=True).stdout or '{"chars":[]}')['chars']
size = lambda c: os.path.getsize(f"/home/user/work/facts/{c.get('base', c['id']) if mode == 'variant' else c['id']}.md") // 1000
items, cur, tot = [], [], 0
for c in sorted(chars, key=size, reverse=True):
    s = size(c)
    if mode != 'single' or s >= 60: items.append(c); continue
    if cur and (tot + s > 120 or len(cur) == 3): items.append({'batch': cur}); cur, tot = [], 0
    cur.append(c); tot += s
if cur: items.append({'batch': cur})
print(json.dumps({'items': items}, ensure_ascii=False))
print(f'{len(chars)} chars -> {len(items)} agents', file=sys.stderr)
