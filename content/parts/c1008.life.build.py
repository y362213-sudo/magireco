import json,re
P='/home/user/work/content/parts/'
def r(n): return open(P+f'c1008.life.{n}.md',encoding='utf-8').read().strip()
rel=[]
for blk in re.split(r'^@@ ',r('rel'),flags=re.M):
    blk=blk.strip()
    if not blk: continue
    head,md=blk.split('\n',1)
    to,ty=head.split('|',1)
    rel.append({"to":to.strip(),"ty":ty.strip(),"md":md.strip()})
out={"secs":[
 {"id":"person","t":"性格與喜好","md":r('person')},
 {"id":"details","t":"設定細節","md":r('details')},
 {"id":"notes","t":"考據筆記","md":r('notes')}],
 "rel":rel}
json.dump(out,open(P+'c1008.life.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(len(rel), sum(len(s['md']) for s in out['secs'])+sum(len(x['md']) for x in rel))
