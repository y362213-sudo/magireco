#!/usr/bin/env python3
"""Progress report: character pages by mode, parts, and articles. Usage: progress.py [--list]"""
import json, subprocess, os, sys
W='/home/user/work'
reg=[r for r in json.load(open(f'{W}/agg/char_registry.json')) if r.get('page')]
jobs=json.loads(subprocess.run(['python3','/home/user/tools/char_jobs.py']+[r['id'] for r in reg],capture_output=True,text=True).stdout)
done=lambda i: os.path.exists(f'{W}/content/pages/{i}.json')
for m in ('multi','single','variant'):
    js=[j for j in jobs if j['mode']==m]; d=[j for j in js if done(j['id'])]
    print(f'角色頁 {m}: {len(d)}/{len(js)}')
    if '--list' in sys.argv and m=='multi':
        print('  完成：'+'、'.join(j['name'] for j in d))
        for j in js:
            if not done(j['id']):
                pd=sum(1 for p in j['parts'] if p['done']); print(f"  未完成 {j['name']}：分段 {pd}/{len(j['parts'])}")
plan=json.load(open(f'{W}/plan/articles_plan.json'))['articles']
for c in ('world','systems','potential'):
    a=[x for x in plan if x['cat']==c]; d=[x for x in a if os.path.exists(f"{W}/content/articles/{x['slug']}.json")]
    print(f'專題 {c}: {len(d)}/{len(a)}')
    if '--list' in sys.argv and c!='potential': print('  完成：'+'、'.join(x['t'] for x in d))
