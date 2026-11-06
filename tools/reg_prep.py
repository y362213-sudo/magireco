#!/usr/bin/env python3
"""Prepare registry-normalization batches.
Adds to every x: key: first chunk, a pre-cluster id (same normalized name), and a hint of a possible playable-character id.
Writes /home/user/work/agg/reg/bNN.tsv and /home/user/work/agg/reg/batches.json"""
import json, re, glob, os, collections
AGG='/home/user/work/agg'; OUT=f'{AGG}/reg'
IDX=json.load(open('/home/user/chunks/_index.json')); ORDER={c['id']:i for i,c in enumerate(IDX)}
reg=json.load(open(f'{AGG}/char_registry.json',encoding='utf-8'))
rows=[]
with open(f'{AGG}/keys.tsv',encoding='utf-8') as f:
    head=f.readline().rstrip('\n').split('\t')
    for l in f: rows.append(dict(zip(head,l.rstrip('\n').split('\t'))))
# first chunk per key
first={}
for p in glob.glob('/home/user/notes/c*.json'):
    ch=os.path.basename(p)[:-5]; d=json.load(open(p))
    for e in d.get('entities',[]):
        k=(e.get('key') or '').strip()
        if k.startswith('x:'): k='x:'+k[2:].strip()
        if k and (k not in first or ORDER[ch]<ORDER[first[k]]): first[k]=ch
def nz(s):
    s=re.sub(r'[（(][^）)]*[）)]','',s or '')
    s=re.sub(r'[\s　・･·=＝「」『』〈〉【】“”"\'’ー～〜]','',s)
    s=s.replace('キュウべえ','キュゥべえ').replace('キュゥべぇ','キュゥべえ').replace('べ','べ')
    return s.lower()
# character name index
cname={}
for r in reg:
    cid=r['base'] or r['id'] if not r.get('page') else r['id']
    for n in [r['name'],r['jp']]+r.get('aliases',[]):
        n2=nz(n)
        if len(n2)>=2: cname.setdefault(n2,set()).add(r['id'] if r.get('page') else (r['base'] or r['id']))
given={}  # given names that are unique -> id (for "灯花の父" style sort keys)
for r in reg:
    if not r.get('page'): continue
    parts=r['jp'].split(' ')
    if len(parts)==2: given.setdefault(parts[1],set()).add(r['id'])
given={k:list(v)[0] for k,v in given.items() if len(v)==1 and len(k)>=2}
xs=[r for r in rows if r['key'].startswith('x:')]
# union-find clusters by normalized key body and jp names
par={}
def find(a):
    while par.setdefault(a,a)!=a: par[a]=par[par[a]]; a=par[a]
    return a
def uni(a,b): par[find(a)]=find(b)
byname=collections.defaultdict(list)
for r in xs:
    names={nz(r['key'][2:])}|{nz(j) for j in r['jp'].split('/') if j}
    for n in names:
        if len(n)>=2: byname[n].append(r['key'])
for n,ks in byname.items():
    for k in ks[1:]: uni(ks[0],k)
for r in xs:
    k=r['key']; r['cluster']=find(k)
    body=nz(k[2:]); cands=set()
    for n in [body]+[nz(j) for j in r['jp'].split('/') if j]:
        if n in cname: cands|=cname[n]
    r['hint']=','.join(sorted(cands))
    r['first']=first.get(k,'')
    rel=next((given[g] for g in given if g in k[2:]),'')
    r['rel']=rel
cl=collections.defaultdict(list)
for r in xs: cl[r['cluster']].append(r)
def w(r): return int(r['facts'])+int(r['refs'])
# kind group for each cluster = dominant kind weighted
G={'npc':'npc','character':'npc','other':'misc','':'misc','item':'item','place':'place','concept':'concept','ability':'concept','event':'event',
   'organization':'org','witch':'monster','familiar':'monster','uwasa':'monster','doppel':'monster'}
groups=collections.defaultdict(list)
for c,rs in cl.items():
    kc=collections.Counter()
    for r in rs: kc[G.get(r['kind'].split('/')[0],'misc')]+=w(r)+1
    groups[kc.most_common(1)[0][0]].append(rs)
TARGET=300
batches=[]
for g in ['npc','monster','org','place','item','concept','event','misc']:
    cls=groups.get(g,[])
    if g=='npc': cls.sort(key=lambda rs:(rs[0]['rel'] or 'zzz', ORDER.get(rs[0]['first'],999), nz(rs[0]['key'])))
    elif g in ('event','misc','item'): cls.sort(key=lambda rs:(ORDER.get(min((r['first'] for r in rs if r['first']),default='c999'),999), nz(rs[0]['key'])))
    else: cls.sort(key=lambda rs:nz(rs[0]['key']))
    n=sum(len(rs) for rs in cls); nb=max(1,round(n/TARGET)); per=n/nb
    cur=[]; cnt=0
    for rs in cls:
        cur.extend(rs); cnt+=len(rs)
        if cnt>=per and len(batches)<999:
            batches.append((g,cur)); cur=[]; cnt=0
    if cur: batches.append((g,cur))
meta=[]
for i,(g,rs) in enumerate(batches):
    bid=f'b{i:02d}'
    with open(f'{OUT}/{bid}.tsv','w',encoding='utf-8') as f:
        f.write('key\tfacts\trefs\tchunks\tkind\tjp\tzh\tsample\tcluster\thint\tfirst\n')
        for r in sorted(rs,key=lambda r:(r['cluster'],-w(r))):
            f.write('\t'.join([r['key'],r['facts'],r['refs'],r['chunks'],r['kind'],r['jp'],r['zh'],r['sample'],r['cluster'],r['hint'],r['first']])+'\n')
    meta.append({'id':bid,'group':g,'n':len(rs),'w':sum(w(r) for r in rs),'hints':sum(1 for r in rs if r['hint']),'multi':sum(1 for c in set(r['cluster'] for r in rs) if sum(1 for r in rs if r['cluster']==c)>1)})
json.dump(meta,open(f'{OUT}/batches.json','w'),ensure_ascii=False,indent=1)
print(len(xs),'x keys ->',len(cl),'clusters ->',len(batches),'batches')
for m in meta: print(m)
