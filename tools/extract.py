import json,os,re,sys
SRC='/home/user/raw/x/魔紀七年遊戲文本/Scenarios_full'
OUT='/home/user/corpus'
def numkey(s):
    return [int(t) if t.isdigit() else t for t in re.split(r'(\d+)',s)]
TEXT=[('nameLeft','textLeft'),('nameRight','textRight'),('nameCenter','textCenter'),
      ('nameAvLeft','textAvLeft'),('nameAvRight','textAvRight'),('nameAvCenter','textAvCenter')]
TAG=re.compile(r'\[[^\]]*\]')
KEEP=re.compile(r'\[text[A-Za-z]+:([^\]]*)\]')
def clean(t):
    t=KEEP.sub(lambda m: m.group(1), t)
    return TAG.sub('',t).replace('@','').replace('\\n','').replace('\n','').strip()
def lines_of(d):
    out=[]; last={}
    st=d.get('story',d)
    groups=[k for k in st if isinstance(st[k],list)] if isinstance(st,dict) else []
    groups.sort(key=numkey)
    for g in groups:
        for turn in st[g]:
            if not isinstance(turn,dict): continue
            for nk,tk in TEXT:
                if nk in turn and turn[nk]: last[nk]=turn[nk]
                if tk in turn and turn[tk]:
                    nm=turn.get(nk) or last.get(nk) or '？'
                    out.append((nm,clean(turn[tk])))
            if turn.get('narration'):
                out.append(('〔旁白〕',clean(turn['narration'])))
            if turn.get('Fnarration'):
                out.append(('〔旁白〕',clean(turn['Fnarration'])))
            ts=turn.get('textSelect')
            if ts: out.append(('〔選項〕',clean(str(ts))))
    res=[]
    for nm,t in out:
        if not t: continue
        if res and res[-1][0]==nm: res[-1][1].append(t)
        else: res.append((nm,[t]))
    return [(nm if nm.startswith('〔') else nm+'：')+'　'.join(ts) for nm,ts in res]
stats=[]
for cat in sorted(os.listdir(SRC)):
    cp=os.path.join(SRC,cat)
    for unit in sorted(os.listdir(cp)):
        up=os.path.join(cp,unit)
        if not os.path.isdir(up): continue
        files=[]
        for root,ds,fs in os.walk(up):
            for f in fs:
                if f.endswith('.json'): files.append(os.path.join(root,f))
        files.sort(key=lambda p: numkey(os.path.relpath(p,up)))
        buf=[]
        for p in files:
            try: d=json.load(open(p,encoding='utf-8'))
            except Exception: continue
            ls=lines_of(d)
            if ls:
                buf.append(f"## {os.path.relpath(p,up)}")
                buf.extend(ls)
        os.makedirs(os.path.join(OUT,cat),exist_ok=True)
        txt='\n'.join(buf)
        safe=unit.replace('/','_')
        open(os.path.join(OUT,cat,safe+'.txt'),'w',encoding='utf-8').write(f"# {cat} / {unit}\n"+txt+"\n")
        stats.append((cat,unit,len(txt)))
import csv
with open(os.path.join(OUT,'_index.tsv'),'w',encoding='utf-8') as f:
    for s in stats: f.write('\t'.join(map(str,s))+'\n')
tot={}
for c,u,n in stats: tot[c]=tot.get(c,0)+n
print(tot, sum(tot.values()))
