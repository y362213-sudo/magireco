import json,re,sys,glob,os
files=glob.glob('/home/user/corpus_dd/**/*.txt',recursive=True)
idx={}
for f in files:
    sc=None
    for line in open(f,encoding='utf-8'):
        if line.startswith('## '):
            m=re.match(r'## (\d{6}-\d+)',line); sc=m.group(1) if m else None
            if sc is None:
                m=re.match(r'## (\d{6}-\d+)',line.replace('## ','## '))
            continue
        if sc: idx.setdefault(sc,[]).append(line)
p=json.load(open(sys.argv[1]))
txt=json.dumps(p,ensure_ascii=False)
for m in re.finditer(r'\{\{src:([^}|]*)(?:\|([^}]*))?\}\}',json.loads(json.dumps(txt))):
    head,q=m.group(1),m.group(2)
    scs=re.findall(r'(\d{6}-\d+)',head)
    if not q: continue
    q=q.replace('\\"','"')
    ok=any(q in ''.join(idx.get(s,[])) for s in scs)
    if not ok:
        where=[s for s,l in idx.items() if q in ''.join(l)]
        print('MISS',scs,q[:30],'-> found in',where[:3])
print('done')
