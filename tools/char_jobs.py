#!/usr/bin/env python3
"""Build character-page jobs for the writing workflow.
Usage: char_jobs.py [ids...]  -> prints JSON list of jobs (skips finished pages / parts)."""
import json, re, os, sys, math
W='/home/user/work'; F=f'{W}/facts'; S=f'{W}/facts_split'; P=f'{W}/content/pages'; PT=f'{W}/content/parts'
LIMIT=110_000; SINGLE=130_000
IDX=json.load(open('/home/user/chunks/_index.json')); CAT={i:c['cat'] for i,c in enumerate(IDX)}
reg=json.load(open(f'{W}/agg/char_registry.json',encoding='utf-8')); REG={r['id']:r for r in reg}
files=json.load(open(f'{W}/agg/char_files.json',encoding='utf-8'))
CORE=('基本資料','願望','固有魔法','戰鬥','魔女化身','能力','結局','外貌','所屬','戰力表現','潛在可能','契約','靈魂寶石','武器','變身')
STORY=('劇情動向','經歷')
CATZH={'main_story':'主線','Scene0主线':'Scene0','Scene0支线':'Scene0','character_story':'角色劇情','costume_story':'服裝劇情','event_story':'活動劇情','mirror_story':'鏡界','login_story':'登入劇情'}
def rng_label(a,b):
    cats=[]
    for i in range(a,b+1):
        z=CATZH[CAT[i]]
        if z not in cats: cats.append(z)
    return f'c{a:03d}–c{b:03d}（{"、".join(cats)}）'
def job(cid):
    r=REG[cid]; d=f'{F}/{cid}.md'
    j={'id':cid,'name':r['name'],'jp':r['jp'],'files':files.get(cid,[]),'out':f'{P}/{cid}.json','done':os.path.exists(f'{P}/{cid}.json')}
    if not os.path.exists(d):
        b=r.get('base'); j.update(mode='variant',base=b,baseName=REG[b]['name'] if b in REG else '',digest=f'{F}/{b}.md'); return j
    txt=open(d,encoding='utf-8').read(); j['digest']=d
    head,*secs=re.split(r'\n(?=## )',txt)
    sz={s.split('\n',1)[0][3:].split('（')[0]:s for s in secs}
    tl=sz.get('時間線事件','')
    if len(txt.encode())-len(tl.encode())<=SINGLE:
        j['mode']='single'; return j
    j['mode']='multi'; os.makedirs(f'{S}/{cid}',exist_ok=True)
    core=[s for k,s in sz.items() if any(c in k for c in CORE)]
    story=[s for k,s in sz.items() if k in STORY]
    rel=sz.get('關係','')
    life=[s for k,s in sz.items() if s not in core and s not in story and k not in ('關係','時間線事件') and not k.startswith('出現分塊')]
    parts=[]
    def wr(name,body,label=''):
        p=f'{S}/{cid}/{name}.md'; open(p,'w',encoding='utf-8').write(head+'\n\n'+body)
        out=f'{PT}/{cid}.{name}.json'
        parts.append({'key':name,'path':p,'label':label,'out':out,'done':os.path.exists(out)})
    wr('core','\n\n'.join(core))
    # story pieces by chunk range
    lines=[]
    for s in story:
        t=s.split('\n',1)[0][3:].split('（')[0]
        for l in s.split('\n')[1:]:
            m=re.match(r'- \[c(\d{3})\]',l)
            if m: lines.append((int(m.group(1)),t,l))
    lines.sort(key=lambda x:x[0])
    tot=sum(len(l.encode()) for _,_,l in lines); n=max(1,math.ceil(tot/LIMIT)); per=tot/n
    groups=[[]]; acc=0
    for ch in sorted({c for c,_,_ in lines}):
        cl=[x for x in lines if x[0]==ch]; b=sum(len(x[2].encode()) for x in cl)
        if acc+b>per*1.08 and groups[-1] and len(groups)<n: groups.append([]); acc=0
        groups[-1].extend(cl); acc+=b
    for k,g in enumerate(groups,1):
        a,b=g[0][0],g[-1][0]
        body=''
        for t in STORY:
            ls=[x[2] for x in g if x[1]==t]
            if ls: body+=f'## {t}（{len(ls)}，僅 {rng_label(a,b)}）\n'+'\n'.join(ls)+'\n\n'
        wr(f'story{k}',body,rng_label(a,b))
    if tl: open(f'{S}/{cid}/timeline.md','w',encoding='utf-8').write(head+'\n\n'+tl)
    lifebody='\n\n'.join(life)
    if len(lifebody.encode())+len(rel.encode())<=LIMIT: wr('life',lifebody+'\n\n'+rel)
    else:
        wr('person',lifebody); wr('rel',rel)
    j['parts']=parts; j['timeline']=f'{S}/{cid}/timeline.md'; j['nstory']=len(groups)
    return j
if __name__=='__main__':
    ids=sys.argv[1:] or [r['id'] for r in reg if r.get('page')]
    jobs=[job(i) for i in ids]
    jobs=[j for j in jobs if not j['done']]
    print(json.dumps(jobs,ensure_ascii=False))
