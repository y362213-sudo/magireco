import os,hashlib,re,json
C='/home/user/corpus'
seen={}; tot=0; dup=0; units=[]
order=['main_story','Scene0主线','Scene0支线','character_story','event_story','mirror_story','costume_story','login_story']
for cat in order:
    for f in sorted(os.listdir(os.path.join(C,cat))):
        t=open(os.path.join(C,cat,f),encoding='utf-8').read()
        secs=re.split(r'\n(?=## )',t)
        keep=[secs[0]]
        for s in secs[1:]:
            body=s.split('\n',1)[1] if '\n' in s else ''
            h=hashlib.md5(body.encode()).hexdigest()
            tot+=len(body)
            if h in seen and len(body)>0:
                dup+=len(body); keep.append(s.split('\n',1)[0]+f'\n（與 {seen[h]} 相同，略）')
            else:
                seen[h]=f"{cat}/{f[:-4]} {s.split(chr(10),1)[0][3:]}"
                keep.append(s)
        units.append((cat,f[:-4],'\n'.join(keep)))
print(tot,dup)
os.makedirs('/home/user/corpus_dd',exist_ok=True)
idx=[]
for cat,u,t in units:
    os.makedirs(f'/home/user/corpus_dd/{cat}',exist_ok=True)
    open(f'/home/user/corpus_dd/{cat}/{u}.txt','w',encoding='utf-8').write(t)
    idx.append({'cat':cat,'unit':u,'chars':len(t)})
json.dump(idx,open('/home/user/corpus_dd/_index.json','w',encoding='utf-8'),ensure_ascii=False,indent=0)
from collections import Counter
c=Counter();
for i in idx: c[i['cat']]+=i['chars']
print(c, sum(c.values()))
