import json,sys,re,glob
# verify every {{src:...|quote}} quote appears in corpus (whitespace-insensitive)
p=json.load(open(sys.argv[1],encoding='utf-8'))
def walk(o):
    if isinstance(o,str): yield o
    elif isinstance(o,list):
        for x in o: yield from walk(x)
    elif isinstance(o,dict):
        for x in o.values(): yield from walk(x)
allt='\n'.join(walk(p))
corpus={}
def norm(s): return re.sub(r'[\s　…・]','',s)
files=glob.glob('/home/user/corpus_dd/**/*.txt',recursive=True)
for m in re.finditer(r'\{\{src:([^}|]*)\|([^}]*)\}\}',allt):
    code=m.group(1).split()[0]; q=m.group(2)
    cands=[f for f in files if f.split('/')[-1].startswith(code+' ') or f.split('/')[-1].startswith(code.split('-')[0]+' ') or f.split('/')[-1].startswith(code+'-') or f.split('/')[-1].startswith(code)]
    ok=False
    for f in cands:
        if f not in corpus: corpus[f]=norm(open(f,encoding='utf-8').read())
        if norm(q) in corpus[f]: ok=True;break
    if not ok: print('MISS',code,q)
print('quotes checked')
