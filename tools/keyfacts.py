#!/usr/bin/env python3
"""Print the reader-note facts recorded under one or more entity keys.
Usage: python3 keyfacts.py 'x:キュゥべえ' ['x:インキュベーター' ...] [--max N]"""
import json, glob, os, sys
args = sys.argv[1:]; mx = 40
if '--max' in args:
    i = args.index('--max'); mx = int(args[i+1]); del args[i:i+2]
IDX = json.load(open('/home/user/chunks/_index.json')); ORDER = {c['id']: i for i, c in enumerate(IDX)}
want = {a.strip() for a in args}
out = {k: [] for k in want}; rel = {k: [] for k in want}
for p in sorted(glob.glob('/home/user/notes/c*.json'), key=lambda p: ORDER.get(os.path.basename(p)[:-5], 999)):
    ch = os.path.basename(p)[:-5]; d = json.load(open(p, encoding='utf-8'))
    for e in d.get('entities', []):
        k = (e.get('key') or '').strip()
        if k.startswith('x:'): k = 'x:' + k[2:].strip()
        if k in want:
            for f in e.get('facts', []):
                out[k].append(f"[{ch}] ({e.get('name_jp','')}/{e.get('name_zh','')}) {f.get('cat','')}: {f.get('text','')} ｜{f.get('src','')}")
    for r in d.get('relations', []):
        for side in ('a', 'b'):
            k = (r.get(side) or '').strip()
            if k in want:
                rel[k].append(f"[{ch}] {r.get('a')} —{r.get('type','')}→ {r.get('b')}: {r.get('text','')}")
for k in args:
    k = k.strip()
    print(f'=== {k}: {len(out[k])} facts, {len(rel[k])} relations')
    for x in out[k][:mx]: print(' ', x[:300])
    if len(out[k]) > mx: print(f'  …(+{len(out[k])-mx} more)')
    for x in rel[k][:max(5, mx//4)]: print('  R', x[:200])
