#!/usr/bin/env python3
"""Wait until deadline (UTC HH:MM) or token cap (M, non-cache since START) is reached; then wait until any listed lane
starts a new agent (its previous one finished) or ends, print that lane and exit. Usage: lane_watch.py START HH:MM CAP_M run_id..."""
import sys, time, json, glob, datetime as dt, subprocess
start, dl, cap, runs = sys.argv[1], sys.argv[2], float(sys.argv[3]), sys.argv[4:]
B = '/root/.claude/projects/-home-user-magireco/f50fe67c-cc87-5b20-b5ec-cd41c284360e/subagents/workflows'
def used():
    t = 0
    for f in glob.glob('/root/.claude/projects/-home-user-magireco/**/agent-*.jsonl', recursive=True):
        for l in open(f):
            try: m = json.loads(l)
            except Exception: continue
            u = (m.get('message') or {}).get('usage') if isinstance(m.get('message'), dict) else None
            if u and m.get('timestamp', '') >= start:
                t += u.get('output_tokens', 0) + u.get('input_tokens', 0) + u.get('cache_creation_input_tokens', 0)
    return t / 1e6
def starts(r): return sum(1 for l in open(f'{B}/{r}/journal.jsonl') if '"type":"started"' in l)
def ended(r): return any(('"type":"completed"' in l or '"type":"failed"' in l) for l in open(f'{B}/{r}/journal.jsonl'))
while dt.datetime.utcnow().strftime('%H:%M') < dl and used() < cap: time.sleep(60)
print(f'trigger at {dt.datetime.utcnow():%H:%M} UTC, used {used():.1f}M', flush=True)
n = {r: starts(r) for r in runs}
while True:
    for r in runs:
        if ended(r): print(f'ENDED {r}'); sys.exit(0)
        if starts(r) > n[r]: print(f'HANDOFF {r} at {dt.datetime.utcnow():%H:%M:%S} UTC -> TaskStop it'); sys.exit(0)
    time.sleep(10)
