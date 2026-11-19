import json
d='/home/user/work/content/parts/'
rd=lambda f: open(d+'c1025life/'+f,encoding='utf-8').read().strip()
secs=[
 {"id":"person","t":"性格與喜好","md":rd('person.md')},
 {"id":"details","t":"設定細節","md":rd('details.md')},
 {"id":"notes","t":"考據筆記","md":rd('notes.md')},
]
rel=[]
for block in rd('rel.txt').split('\n\n'):
    lines=block.strip().split('\n')
    if not lines or not lines[0]: continue
    to,ty=lines[0].split('|',1)
    rel.append({"to":to.strip(),"ty":ty.strip(),"md":'\n'.join(lines[1:]).strip()})
json.dump({"secs":secs,"rel":rel},open(d+'c1025.life.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(len(rel), sum(len(s['md']) for s in secs)+sum(len(r['md']) for r in rel))
