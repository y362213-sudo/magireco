#!/usr/bin/env python3
"""Write per-family entity lists for cross-batch reconciliation (from reg/combined.json)."""
import json, collections
R='/home/user/work/agg/reg'
c=json.load(open(f'{R}/combined.json',encoding='utf-8'))
ents=c['entities']
FAM={'npc':'people','place':'places','organization':'places','concept':'concepts','ability':'concepts','term':'concepts','item':'items',
     'witch':'monsters','familiar':'monsters','uwasa':'monsters','doppel':'monsters','event':'events'}
def line(e):
    ks=e.get('keys',[])
    return '\t'.join([e['uid'],e.get('kind',''),e.get('name',''),e.get('jp',''),'/'.join(e.get('aliases',[])[:6]),str(e.get('w',0)),'P' if e.get('page') else '-',str(len(ks)),' '.join(ks[:3])[:80],(e.get('short') or '')[:70]]).replace('\n',' ')
H='uid\tkind\tname\tjp\taliases\tw\tpage\tnkeys\tkeys(前3)\tshort\n'
fams=collections.defaultdict(list)
for e in ents: fams[FAM.get(e.get('kind'),'concepts')].append(e)
for f,es in fams.items():
    es.sort(key=lambda e:(e.get('jp') or e.get('name') or ''))
    open(f'{R}/fam_{f}.tsv','w',encoding='utf-8').write(H+'\n'.join(line(e) for e in es)+'\n')
    print(f,len(es))
with open(f'{R}/all_index.tsv','w',encoding='utf-8') as fo:
    fo.write('uid\tkind\tname\tjp\taliases\tw\n')
    for e in sorted(ents,key=lambda e:e.get('jp','')):
        fo.write('\t'.join([e['uid'],e.get('kind',''),e.get('name',''),e.get('jp',''),'/'.join(e.get('aliases',[])[:6]),str(e.get('w',0))]).replace('\n',' ')+'\n')
