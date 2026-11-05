import os,re,json
C='/home/user/corpus_dd'; OUT='/home/user/chunks'
TARGET=55000
order=['main_story','Scene0主线','Scene0支线','character_story','costume_story','event_story','mirror_story','login_story']
chunks=[]; cur=[]; curlen=0; curcat=None
def flush():
    global cur,curlen
    if cur: chunks.append((curcat,cur)); cur=[]; curlen=0
for cat in order:
    flush(); curcat=cat
    for f in sorted(os.listdir(f'{C}/{cat}')):
        t=open(f'{C}/{cat}/{f}',encoding='utf-8').read()
        unit=f[:-4]
        secs=re.split(r'\n(?=## )',t)
        body=secs[1:]
        if not body: continue
        part=[]; plen=0; pi=1
        pieces=[]
        for s in body:
            if plen+len(s)>TARGET and part:
                pieces.append(part); part=[]; plen=0
            part.append(s); plen+=len(s)
        if part: pieces.append(part)
        for k,p in enumerate(pieces):
            label=unit if len(pieces)==1 else f"{unit}（第{k+1}/{len(pieces)}段）"
            txt=f"\n\n=============== 【{cat} / {label}】 ===============\n"+'\n'.join(p)
            if curlen+len(txt)>TARGET*1.15 and cur: flush(); curcat=cat
            cur.append((label,txt)); curlen+=len(txt)
            if curlen>=TARGET: flush(); curcat=cat
flush()
idx=[]
for n,(cat,items) in enumerate(chunks):
    cid=f"c{n:03d}"
    txt=f"# 分塊 {cid}（{cat}）\n# 收錄單元：\n"+''.join(f"#  - {l}\n" for l,_ in items)+''.join(t for _,t in items)
    open(f'{OUT}/{cid}.txt','w',encoding='utf-8').write(txt)
    idx.append({'id':cid,'cat':cat,'units':[l for l,_ in items],'chars':len(txt),'lines':txt.count('\n')})
json.dump(idx,open(f'{OUT}/_index.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
from collections import Counter
print(len(idx), Counter(i['cat'] for i in idx), max(i['chars'] for i in idx), min(i['chars'] for i in idx))
