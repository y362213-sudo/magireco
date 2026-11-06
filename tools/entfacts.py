#!/usr/bin/env python3
"""Print reader-note facts for all keys of one or more registry entities (by uid 'bNN:e-xxx' from reg/combined.json).
Usage: python3 entfacts.py 'b02:e-foo' ['b07:e-bar' ...] [--max N]"""
import json, sys, subprocess
args=sys.argv[1:]; mx='12'
if '--max' in args:
    i=args.index('--max'); mx=args[i+1]; del args[i:i+2]
c=json.load(open('/home/user/work/agg/reg/combined.json',encoding='utf-8'))
by={e['uid']:e for e in c['entities']}
mapped={}
for k,v in c['keytarget'].items(): mapped.setdefault(v,[]).append(k)
for u in args:
    e=by.get(u)
    if not e: print(f'### {u}: not found'); continue
    keys=sorted(set(e.get('keys',[]))|set(mapped.get(u,[])))
    print(f"### {u} [{e.get('kind')}] {e.get('name')} / {e.get('jp')} — {e.get('short','')}")
    subprocess.run(['python3','/home/user/tools/keyfacts.py',*keys,'--max',mx])
