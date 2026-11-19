import json
P='/home/user/work/content/parts/'
E=P+'c1025edit/'
core=json.load(open(P+'c1025.core.json'))
rd=lambda k: open(E+f'c1025.edit.{k}.md',encoding='utf-8').read().strip()
T=[('overview','概要'),('wish','願望與契約'),('magic','固有魔法'),('battle','戰鬥與魔女化身'),('story','經歷'),('person','性格與喜好'),('details','設定細節'),('power','戰力評估'),('potential','未現的可能'),('notes','考據筆記')]
secs=[{"id":i,"t":t,"md":rd(i)} for i,t in T]
rel=[]
for block in open(E+'c1025.edit.rel.txt',encoding='utf-8').read().strip().split('\n\n'):
    lines=block.strip().split('\n')
    to,ty=lines[0].split('|',1)
    rel.append({"to":to.strip(),"ty":ty.strip(),"md":'\n'.join(lines[1:]).strip()})
info=json.load(open(E+'info.json')) if __import__('os').path.exists(E+'info.json') else core['info']
page={"id":"c1025","tag":core['tag'],"alias":core['alias'],"info":info,"secs":secs,"rel":rel,"relAfter":"person"}
json.dump(page,open('/home/user/work/content/pages/c1025.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
n=len(page['tag'])+len(page['alias'])+sum(len(a)+len(b) for a,b in info)+sum(len(s['md']) for s in secs)+sum(len(r['md'])+len(r['ty']) for r in rel)
print(f"chars={n} secs={len(secs)} rel={len(rel)}")
