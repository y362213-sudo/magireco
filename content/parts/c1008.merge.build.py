import json,re
P='/home/user/work/content/parts/'
def r(n): return open(P+n,encoding='utf-8').read().strip()
core=json.load(open(P+'c1008.core.json',encoding='utf-8'))
life=json.load(open(P+'c1008.life.json',encoding='utf-8'))
battle=[s for s in core['secs'] if s['id']=='battle'][0]['md']
power=[s for s in core['secs'] if s['id']=='power'][0]['md']
potential=[s for s in core['secs'] if s['id']=='potential'][0]['md']
story='\n\n'.join(r(f'c1008.merge.story.{p}.md') for p in ['p1','p1b','p2','p3','p4'])
secs=[
 {"id":"overview","t":"概要","md":r('c1008.merge.overview.md')},
 {"id":"wish","t":"願望與契約","md":r('c1008.merge.wish.md')},
 {"id":"magic","t":"固有魔法","md":r('c1008.merge.magic.md')},
 {"id":"battle","t":"戰鬥與魔女化身","md":battle},
 {"id":"story","t":"經歷","md":story},
 {"id":"person","t":"性格與喜好","md":r('c1008.merge.person.md')},
 {"id":"details","t":"設定細節","md":r('c1008.merge.details.md')},
 {"id":"power","t":"戰力評估","md":power},
 {"id":"potential","t":"未現的可能","md":potential},
 {"id":"notes","t":"考據筆記","md":r('c1008.merge.notes.md')},
]
def parse_rel(txt):
    out=[]
    for blk in re.split(r'^@@ ',txt,flags=re.M):
        blk=blk.strip()
        if not blk: continue
        head,md=blk.split('\n',1); to,ty=head.split('|',1)
        out.append({"to":to.strip(),"ty":ty.strip(),"md":md.strip()})
    return out
rel=life['rel']+parse_rel(r('c1008.merge.rel_extra.md'))
first=['c1012','c1044','c1007','c1014','c1006','c1001','c1015','e-witch-embryo-eve','e-kyubey','c1005','c1004','c1003','c2005','c1018','c1019','c3034','c1016','c1024']
seen=set(); 
for x in rel: assert x['to'] not in seen, x['to']; seen.add(x['to'])
rel=sorted(rel,key=lambda x:(first.index(x['to']) if x['to'] in first else len(first)))
# normalize src labels
NUM='零一二三四五六七八九十'
def cn(n):
    n=int(n)
    if n<=10: return NUM[n]
    if n<20: return '十'+NUM[n-10]
    return NUM[n//10]+'十'+(NUM[n%10] if n%10 else '')
def norm_label(lab):
    lab=re.sub(r'AS(第[IⅠ]+部)',r'Another Story \1',lab)
    lab=re.sub(r'第(I{1,2})部第(\d+)章',lambda m:('第一部' if m.group(1)=='I' else '第二部')+'第'+cn(m.group(2))+'章',lab)
    lab=re.sub(r'(?<=[^\s\d])(角色劇情|服裝劇情)',r' \1',lab)
    return lab
def norm(t):
    return re.sub(r'\{\{src:([^}|]*)',lambda m:'{{src:'+norm_label(m.group(1)),t)
for s in secs: s['md']=norm(s['md'])
for x in rel: x['md']=norm(x['md'])
page={"id":"c1008","tag":core['tag'],"alias":core['alias'],"info":core['info'],"secs":secs,"rel":rel,"relAfter":"person"}
json.dump(page,open('/home/user/work/content/pages/c1008.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(len(secs),len(rel))
