#!/usr/bin/env python3
"""Combine per-batch registry results (work/agg/reg/bNN.json).
  check   : coverage + map-target validation, cross-batch duplicate candidates -> reg/candidates.json, reg/combined.json
  final   : apply reg/recon_*.json decisions -> work/agg/keymap.json, work/agg/entities_draft.json
"""
import json, re, sys, glob, os, collections
AGG='/home/user/work/agg'; R=f'{AGG}/reg'
reg=json.load(open(f'{AGG}/char_registry.json',encoding='utf-8'))
REG={r['id']:r for r in reg}
def page_of(cid):
    r=REG.get(cid)
    if not r: return None
    return cid if r.get('page') else (r.get('base') or cid)
rows=[]
with open(f'{AGG}/keys.tsv',encoding='utf-8') as f:
    head=f.readline().rstrip('\n').split('\t')
    for l in f: rows.append(dict(zip(head,l.rstrip('\n').split('\t'))))
W={r['key']:int(r['facts'])+int(r['refs']) for r in rows}
XKEYS=[r['key'] for r in rows if r['key'].startswith('x:')]
CKEYS=[r['key'] for r in rows if re.fullmatch(r'c\d{4}',r['key'])]
def nz(s):
    s=re.sub(r'[（(][^）)]*[）)]','',s or '')
    s=re.sub(r'[\s　・･·=＝「」『』〈〉【】“”"\'’ー～〜]','',s)
    return s.replace('キュウべえ','キュゥべえ').lower()
def batch_files():
    return sorted(p for p in glob.glob(f'{R}/b*.json') if re.fullmatch(r'b\d\d[a-z]?\.json', os.path.basename(p)))
def load():
    ents=[]; maps={}; problems=[]
    for p in batch_files():
        b=os.path.basename(p)[:-5]
        try: d=json.load(open(p,encoding='utf-8'))
        except Exception as e: problems.append(f'{b}: bad json {e}'); continue
        for e in d.get('entities',[]):
            e['batch']=b; ents.append(e)
        for k,v in d.get('map',{}).items():
            if k in maps: problems.append(f'{k} mapped in {maps[k][0]} and {b}')
            maps[k]=(b,v)
    return ents,maps,problems
def resolve(ents,maps):
    """return key->canonical target id (entity uid or c id)"""
    key2uid={}; problems=[]
    uid_of={}
    for e in ents:
        e['uid']=f"{e['batch']}:{e['id']}"
        for k in e.get('keys',[]):
            if k in key2uid: problems.append(f'{k} in {key2uid[k]} and {e["uid"]}')
            key2uid[k]=e['uid']
    ids_by_batch=collections.defaultdict(dict)
    for e in ents: ids_by_batch[e['batch']][e['id']]=e['uid']
    ids_any=collections.defaultdict(list)
    for e in ents: ids_any[e['id']].append(e['uid'])
    def tgt(b,v,depth=0):
        if depth>8: return None
        if re.fullmatch(r'c\d{4}',v): return page_of(v) or ('BADC:'+v)
        if v.startswith('x:'):
            if v in key2uid: return key2uid[v]
            if v in maps: return tgt(maps[v][0],maps[v][1],depth+1)
            return 'BADX:'+v
        if v in ids_by_batch[b]: return ids_by_batch[b][v]
        if len(ids_any.get(v,[]))==1: return ids_any[v][0]
        return 'BADE:'+v
    out=dict(key2uid)
    for k,(b,v) in maps.items():
        if k in key2uid: problems.append(f'{k} both mapped and in entity'); continue
        out[k]=tgt(b,v)
    return out,problems
def cmd_check():
    ents,maps,problems=load()
    k2,pr=resolve(ents,maps); problems+=pr
    done=set(batch_files())
    missing=[k for k in XKEYS if k not in k2]
    extra=[k for k in k2 if k not in W]
    bad={k:v for k,v in k2.items() if v and v.startswith('BAD')}
    print(f'batches={len(done)} entities={len(ents)} pages={sum(1 for e in ents if e.get("page"))} mapped={len(maps)}')
    print(f'missing={len(missing)} extra={len(extra)} badtargets={len(bad)} problems={len(problems)}')
    for x in problems[:20]: print('  P',x)
    for k,v in list(bad.items())[:20]: print('  B',k,v)
    if extra[:10]: print('  extra',extra[:10])
    # weights
    for e in ents: e['w']=sum(W.get(k,0) for k in e.get('keys',[]))+sum(W.get(k,0) for k,v in k2.items() if v==e['uid'] and k not in e.get('keys',[]))
    # cross-batch candidates
    idx=collections.defaultdict(set)
    for e in ents:
        names={nz(e.get('jp','')),nz(e.get('name',''))}|{nz(a) for a in e.get('aliases',[])}|{nz(k[2:]) for k in e.get('keys',[])}
        for n in names:
            if len(n)>=2: idx[n].add(e['uid'])
    par={}
    def find(a):
        while par.setdefault(a,a)!=a: par[a]=par[par[a]]; a=par[a]
        return a
    for n,s in idx.items():
        s=list(s)
        if len({u.split(':')[0] for u in s})<2: continue
        for u in s[1:]: par[find(u)]=find(s[0])
    groups=collections.defaultdict(list)
    for e in ents:
        if e['uid'] in par: groups[find(e['uid'])].append(e)
    cands=[[{k:e.get(k) for k in ('uid','kind','name','jp','aliases','w','page','short')} for e in sorted(g,key=lambda e:-e['w'])] for g in groups.values() if len({e['batch'] for e in g})>1]
    # same id in different batches
    byid=collections.defaultdict(list)
    for e in ents: byid[e['id']].append(e['uid'])
    dupid={i:u for i,u in byid.items() if len(u)>1}
    json.dump(cands,open(f'{R}/candidates.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
    json.dump({'entities':ents,'keytarget':k2},open(f'{R}/combined.json','w',encoding='utf-8'),ensure_ascii=False)
    print(f'cross-batch candidate groups={len(cands)} dup ids={len(dupid)}')
    print(' kinds', collections.Counter(e.get('kind') for e in ents).most_common())
if __name__=='__main__' and sys.argv[1]=='check':
    cmd_check()

def cmd_final():
    ents,maps,problems=load()
    k2,pr=resolve(ents,maps); problems+=pr
    by={e['uid']:e for e in ents}
    par={}
    def find(a):
        while par.setdefault(a,a)!=a: par[a]=par[par[a]]; a=par[a]
        return a
    to_char={}; fixes={}; rename={}; log=[]
    for p in sorted(glob.glob(f'{R}/recon_*.json')):
        if 'pre-refute' in p: continue
        d=json.load(open(p,encoding='utf-8'))
        for m in d.get('merge',[]):
            keep=m['keep']
            if keep not in by: log.append(f'missing keep {keep} in {p}'); continue
            for dr in m.get('drop',[]):
                if dr not in by: log.append(f'missing drop {dr} in {p}'); continue
                par[find(dr)]=find(keep)
            if m.get('name'): rename[keep]=m['name']
        for u,cid in d.get('map',{}).items():
            if u in by and page_of(cid): to_char[u]=page_of(cid)
            else: log.append(f'bad map {u}->{cid}')
        for u,fx in d.get('fix',{}).items():
            if u in by: fixes.setdefault(u,{}).update(fx)
            else: log.append(f'missing fix {u}')
    # build final entities
    groups=collections.defaultdict(list)
    for e in ents: groups[find(e['uid'])].append(e)
    final={}; uid2fid={}
    for root,es in groups.items():
        keep=by[root]
        if any(e['uid'] in to_char for e in es):
            cid=next(to_char[e['uid']] for e in es if e['uid'] in to_char)
            for e in es: uid2fid[e['uid']]=cid
            continue
        f=dict(keep); f.update(fixes.get(root,{}))
        if root in rename: f['name']=rename[root]
        keys=[]; aliases=list(f.get('aliases',[]))
        for e in sorted(es,key=lambda e:e['uid']!=root):
            for k in e.get('keys',[]):
                if k not in keys: keys.append(k)
            if e['uid']!=root:
                for a in [e.get('name'),e.get('jp')]+e.get('aliases',[]):
                    if a and a not in aliases and a!=f.get('name') and a!=f.get('jp'): aliases.append(a)
        f['keys']=keys; f['aliases']=aliases
        f['merged_from']=[e['uid'] for e in es]
        f['w']=sum(W.get(k,0) for k in keys)
        final[root]=f
        for e in es: uid2fid[e['uid']]=root
    # unique ids
    seen=collections.defaultdict(list)
    for root,f in final.items(): seen[f['id']].append(root)
    for i,roots in seen.items():
        if len(roots)>1:
            roots.sort(key=lambda r:-final[r]['w'])
            for n,r in enumerate(roots[1:],2):
                final[r]['id']=f"{i}-{n}"; log.append(f'id collision {i}: {r} -> {final[r]["id"]}')
    for u,r in list(uid2fid.items()):
        if r in final: uid2fid[u]=final[r]['id']
    # keymap
    km={}
    for k,t in k2.items():
        km[k]=t if re.fullmatch(r'c\d{4}',t or '') else uid2fid.get(t,t)
    for k in list(km):
        v=km[k]
        if v and v.startswith('BAD'): log.append(f'bad target {k}->{v}')
    for r in reg:
        if not r.get('page') and r.get('base'): km[r['id']]=r['base']
    out=[]
    for f in final.values():
        page=bool(f.get('page')) or f['w']>=8
        out.append({'id':f['id'],'kind':f.get('kind',''),'name':f.get('name',''),'jp':f.get('jp',''),'aliases':f.get('aliases',[]),
                    'keys':f['keys'],'page':page,'group':f.get('group','') or ('npc' if f.get('kind')=='npc' else ''),'short':f.get('short',''),'w':f['w']})
    out.sort(key=lambda e:(e['kind'],-e['w']))
    json.dump(km,open(f'{AGG}/keymap.json','w',encoding='utf-8'),ensure_ascii=False,indent=0)
    json.dump(out,open(f'{AGG}/entities_draft.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
    open(f'{R}/final_log.txt','w',encoding='utf-8').write('\n'.join(problems+log)+'\n')
    tochar=sum(1 for k,v in km.items() if k.startswith('x:') and re.fullmatch(r'c\d{4}',v or ''))
    print(f'final entities={len(out)} pages={sum(e["page"] for e in out)} x->char={tochar} keymap={len(km)} merged_groups={sum(1 for f in final.values() if len(f["merged_from"])>1)} log={len(problems+log)}')
    print(' pages by kind', collections.Counter(e['kind'] for e in out if e['page']).most_common())
    for l in (problems+log)[:15]: print('  ',l)

if __name__=='__main__' and sys.argv[1]=='final':
    cmd_final()
