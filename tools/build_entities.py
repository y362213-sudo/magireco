#!/usr/bin/env python3
"""Combine char_registry.json (characters) + entities_draft.json (non-character entries) into content/entities.json.
Fields: id, kind, group, name, jp, aliases, short, color, order, keys, page"""
import json, os, re, collections
AGG='/home/user/work/agg'
OUT=os.environ.get('MJK_CONTENT','/home/user/work/content'); os.makedirs(OUT,exist_ok=True)
reg=json.load(open(f'{AGG}/char_registry.json',encoding='utf-8'))
ents=json.load(open(f'{AGG}/entities_draft.json',encoding='utf-8'))
km=json.load(open(f'{AGG}/keymap.json',encoding='utf-8'))
extra=collections.defaultdict(list)
for k,v in km.items():
    if re.fullmatch(r'c\d{4}',v or '') and k!=v: extra[v].append(k)
out=[]
for r in reg:
    if not r.get('page'): continue
    keys=[r['id']]+[k for k in extra.get(r['id'],[]) if k!=r['id']]
    out.append({'id':r['id'],'kind':'character','group':r.get('group',''),'name':r['name'],'jp':r['jp'],'aliases':r.get('aliases',[]),
                'short':r.get('short',''),'color':r.get('color',''),'order':r.get('order',9999),'keys':keys,'page':True,'team':r.get('team','')})
ids={e['id'] for e in out}
for i,e in enumerate(ents):
    if e['id'] in ids: print('collision with character id',e['id']); continue
    out.append({'id':e['id'],'kind':e['kind'],'group':e.get('group',''),'name':e['name'],'jp':e.get('jp',''),'aliases':e.get('aliases',[]),
                'short':e.get('short',''),'color':'','order':i,'keys':e.get('keys',[]),'page':e.get('page',False)})
json.dump(out,open(f'{OUT}/entities.json','w',encoding='utf-8'),ensure_ascii=False,indent=0)
c=collections.Counter(e['kind'] for e in out)
print(f'{OUT}/entities.json: {len(out)} entries; pages={sum(e["page"] for e in out)};', dict(c))
