import json,sys,runpy
cid=sys.argv[1]
d='/home/user/work/content/parts/'
m=runpy.run_path(d+cid+'.meta.py')
META,REL=m['META'],m['REL']
SECS=[('overview','概要'),('wish','願望與契約'),('magic','固有魔法'),('battle','戰鬥與魔女化身'),('story','經歷'),('person','性格與喜好'),('details','設定細節'),('power','戰力評估'),('potential','未現的可能'),('notes','考據筆記')]
if len(sys.argv)>2: SECS=json.loads(sys.argv[2])
import os
secs=[]
for sid,t in SECS:
    f=d+f'{cid}.secs.{sid}.md'
    if os.path.exists(f): secs.append({'id':sid,'t':t,'md':open(f).read().strip()})
p={'id':META['id'],'tag':META['tag'],'alias':META['alias'],'info':META['info'],'secs':secs,'rel':REL,'relAfter':META.get('relAfter','person')}
out=f'/home/user/work/content/pages/{cid}.json'
json.dump(p,open(out,'w'),ensure_ascii=False,indent=1)
json.load(open(out))
print('wrote',out)
