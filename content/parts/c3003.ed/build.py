import json
P='/home/user/work/content/parts/'
D=P+'c3003.ed/'
c=json.load(open(P+'c3003.core.json')); l=json.load(open(P+'c3003.life.json'))
def r(n): return open(D+n,encoding='utf-8').read().strip()
notes=r('notes.md')+'\n'+r('notes.life.md')
secs=[('overview','概要',r('overview.md')),('wish','願望與契約',r('wish.md')),('magic','固有魔法',r('magic.md')),
('battle','戰鬥與魔女化身',r('battle.md')),('story','經歷',r('story.md')),('person','性格與喜好',r('person.md')),
('details','設定細節',r('details.md')),('power','戰力評估',r('power.md')),('potential','未現的可能',r('potential.md')),('notes','考據筆記',notes)]
rel=json.load(open(D+'rel.json')) if __import__('os').path.exists(D+'rel.json') else l['rel']
page={'id':'c3003','tag':c['tag'],'alias':c['alias'],'info':c['info'],
 'secs':[{'id':i,'t':t,'md':m} for i,t,m in secs],'rel':rel,'relAfter':'person'}
json.dump(page,open('/home/user/work/content/pages/c3003.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
n=sum(len(s['md']) for s in page['secs'])+sum(len(x['md']) for x in rel)
print('chars',n,'secs',len(page['secs']),'rel',len(rel))
