#!/usr/bin/env python3
"""Even pacing against a token budget. Prints status and, if under budget, the next queue item as JSON args.
Usage: pace.py            -> report + decision (GO <json> / WAIT)
Config in /home/user/work/pace.json: {"start":"UTC ISO","end":"UTC ISO","budget_M":float,"queue":"path to items json"}"""
import json, glob, os, subprocess, datetime as dt
P = json.load(open('/home/user/work/pace.json'))
base = '/root/.claude/projects/-home-user-magireco'
t = 0
for f in glob.glob(f'{base}/**/agent-*.jsonl', recursive=True):
    for l in open(f):
        try: m = json.loads(l)
        except Exception: continue
        msg = m.get('message'); ts = m.get('timestamp', '')
        if isinstance(msg, dict) and msg.get('usage') and P['start'] <= ts <= P['end']:
            u = msg['usage']; t += u.get('output_tokens', 0) + u.get('input_tokens', 0) + u.get('cache_creation_input_tokens', 0)
used = t / 1e6
p = lambda s: dt.datetime.fromisoformat(s.replace('Z', '')).replace(tzinfo=dt.timezone.utc)
now = dt.datetime.now(dt.timezone.utc)
frac = min(1, max(0, (now - p(P['start'])) / (p(P['end']) - p(P['start']))))
allowed = P['budget_M'] if P.get('mode') == 'asap' else P['budget_M'] * frac
W = '/home/user/work'
lanes = {c['id']: c for c in json.loads(subprocess.run(['python3', '/home/user/tools/char_lanes.py', '1', '--mode', 'multi'], capture_output=True, text=True).stdout or '{"chars":[]}')['chars']}
todo = []
for it in json.load(open(P['queue']))['items']:
    if 'art' in it:
        if not os.path.exists(f"{W}/content/articles/{it['art']}.json"): todo.append(it)
    elif 'batch' in it:
        if not all(os.path.exists(f"{W}/content/pages/{c['id']}.json") for c in it['batch']): todo.append(it)
    elif not os.path.exists(f"{W}/content/pages/{it['id']}.json"):
        todo.append(lanes.get(it['id'], it))
print(f"used {used:.1f}M / budget {P['budget_M']}M (allowed now {allowed:.1f}M, {frac*100:.0f}% of period); remaining items {len(todo)}")
if used >= P['budget_M'] - P.get('margin_M', 1.5): print('STOP')  # budget (almost) reached: stop the running queue at the next agent handoff, start nothing
elif not todo: print('DONE')
elif used < allowed: print('GO ' + json.dumps({'items': [todo[0]]}, ensure_ascii=False))
else: print('WAIT')
