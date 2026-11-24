import json,collections,os
W='/home/user/work'; P=W+'/plan/timeline'
raw=[json.loads(l) for l in open(W+'/agg/timeline_raw.jsonl')]
units={}
for u in json.load(open(W+'/agg/units.json')):
    units.setdefault(u['unit'][:7],u)
def half(evs):
    ch=sorted(set(e['chunk'] for e in evs)); 
    # split by cumulative size
    tot=sum(len(json.dumps(e,ensure_ascii=False)) for e in evs); acc=0; cut=None
    for c in ch:
        acc+=sum(len(json.dumps(e,ensure_ascii=False)) for e in evs if e['chunk']==c)
        if acc>=tot/2: cut=c; break
    return [e for e in evs if e['chunk']<=cut],[e for e in evs if e['chunk']>cut]
by=collections.defaultdict(list)
for e in raw: by[e['era']].append(e)
groups={
 'history': by['ancient']+by['ph']+by['history'],
 'other_world': by['other_world'], 'scene0': by['scene0'],
 'part1': by['part1'], 'unknown': by['unknown'],
}
for era in ['pre_story','part2','event']:
    a,b=half(by[era]); groups[era+'_a']=a; groups[era+'_b']=b
for g,evs in groups.items():
    with open(f'{P}/{g}.jsonl','w') as f:
        for e in evs: f.write(json.dumps(e,ensure_ascii=False)+'\n')
    us=[]; seen=set()
    for e in evs:
        for s in e['src'].split(' / '):
            k=s[:7]
            if k in units and k not in seen:
                seen.add(k); u=units[k]; us.append({'unit':u['unit'],'canon':u['canon'],'when':u['when'],'summary':u['summary'][:400]})
    json.dump(us,open(f'{P}/{g}.units.json','w'),ensure_ascii=False,indent=0)
    print(g,len(evs),os.path.getsize(f'{P}/{g}.jsonl')//1024,'KB units',len(us),os.path.getsize(f'{P}/{g}.units.json')//1024,'KB')
