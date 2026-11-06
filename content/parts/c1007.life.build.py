import json,re
d='/home/user/work/content/parts/'
rd=lambda f: open(d+f,encoding='utf-8').read().strip()
secs=[
 {"id":"person","t":"性格與喜好","md":rd('c1007.life.person.md')},
 {"id":"details","t":"設定細節","md":rd('c1007.life.details.md')},
 {"id":"notes","t":"考據筆記","md":rd('c1007.life.notes.md')},
]
rel=[]
cur=None
for line in rd('c1007.life.rel.md').split('\n'):
    if line.startswith('@@ '):
        to,ty=[x.strip() for x in line[3:].split('|',1)]
        cur={"to":to,"ty":ty,"md":""}; rel.append(cur)
    elif cur is not None:
        cur['md']+=line+'\n'
for r in rel: r['md']=r['md'].strip()
json.dump({"secs":secs,"rel":rel},open(d+'c1007.life.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(len(rel))
