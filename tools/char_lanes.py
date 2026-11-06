#!/usr/bin/env python3
"""Compact workflow args for character pages: char_lanes.py <nlanes> [--mode multi|single|variant|all] [--max N] [ids...]
Prints one JSON args object per lane (one per line), skipping finished pages and marking finished parts."""
import json, subprocess, sys, os
args=sys.argv[1:]; n=int(args.pop(0)); mode='all'; mx=999; ids=[]
while args:
    a=args.pop(0)
    if a=='--mode': mode=args.pop(0)
    elif a=='--max': mx=int(args.pop(0))
    else: ids.append(a)
reg=[r for r in json.load(open('/home/user/work/agg/char_registry.json')) if r.get('page')]
jobs=json.loads(subprocess.run(['python3','/home/user/tools/char_jobs.py']+(ids or [r['id'] for r in reg]),capture_output=True,text=True).stdout)
size=lambda j: os.path.getsize(j['digest']) if os.path.exists(j.get('digest','')) else 0
jobs=[j for j in jobs if mode=='all' or j['mode']==mode]
jobs.sort(key=lambda j:-size(j)); jobs=jobs[:mx]
def compact(j):
    c={'id':j['id'],'name':j['name'],'jp':j['jp'],'mode':j['mode'],'files':j['files']}
    if j['mode']=='variant': c.update(base=j['base'],baseName=j['baseName'])
    if j['mode']=='multi': c['parts']=[[p['key'],p['label']]+([1] if p['done'] else []) for p in j['parts']]
    return c
lanes=[[] for _ in range(n)]
for i,j in enumerate(jobs): lanes[(i % n) if (i//n)%2==0 else n-1-(i % n)].append(compact(j))
for l in lanes:
    if l: print(json.dumps({'chars':l},ensure_ascii=False,separators=(',',':')))
