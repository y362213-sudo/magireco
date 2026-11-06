#!/usr/bin/env python3
"""For each character page, list her own character_story / costume_story files (matched by Japanese name in the file name)."""
import json, os, re
C='/home/user/corpus_dd'
reg=json.load(open('/home/user/work/agg/char_registry.json',encoding='utf-8'))
files={cat:sorted(os.listdir(f'{C}/{cat}')) for cat in ('character_story','costume_story')}
def nz(s): return re.sub(r'[\s　]','',s)
out={}
for r in reg:
    if not r.get('page'): continue
    jp=nz(r['jp']); m=[]
    for cat,fs in files.items():
        for f in fs:
            inner=re.search(r'（(.*)）\.txt$',f)
            if inner and nz(inner.group(1))==jp: m.append(f'{C}/{cat}/{f}')
    if not m:  # fall back: name without the version suffix
        base=re.sub(r'（.*$','',jp)
        for cat,fs in files.items():
            for f in fs:
                inner=re.search(r'（(.*)）\.txt$',f)
                if inner and nz(inner.group(1)).startswith(base) and r['id'][1:] in f[:4]+'x': m.append(f'{C}/{cat}/{f}')
    out[r['id']]=m
json.dump(out,open('/home/user/work/agg/char_files.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('chars',len(out),'with files',sum(1 for v in out.values() if v),'without',[k for k,v in out.items() if not v][:40])
