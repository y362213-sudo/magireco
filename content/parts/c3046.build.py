import json,os
P='/home/user/work/content/parts/'
secs=[('overview','概要',1),('wish','願望與契約',2),('magic','固有魔法',3),('battle','戰鬥與魔女化身',4),('story','經歷',5),('person','性格與喜好',6),('details','設定細節',7),('power','戰力評估',8),('potential','未現的可能',9),('notes','考據筆記',10)]
S=[]
for sid,t,n in secs:
    S.append({'id':sid,'t':t,'md':open(f'{P}c3046.{n}.{sid}.md').read().strip()})
rel=json.load(open(P+'c3046.rel.json'))
page={
 'id':'c3046',
 'tag':'[[e-minagi-free-academy|南凪自由學園]]新聞部的記者，前白羽根，在[[e-kamihama-prison|神濱監獄]]找出捷徑後殉命',
 'alias':'別名：觀鳥さん（自稱）、令ちゃん（郁美等人）、騙子觀鳥（ウソツキ観鳥，國中時的綽號）',
 'info':[
  ['日文名','観鳥 令'],
  ['所屬','前[[e-wings-of-magius|瑪吉斯之翼]]本部直屬[[e-white-feather|白羽根]]（廣報部）；後為[[e-kamihama-magia-union|神濱Magia聯盟]]南組成員'],
  ['居住／出身','[[e-daito-ward|大東區]]出生長大'],
  ['學校／年齡','[[e-minagi-free-academy|南凪自由學園]]中等部三年級，新聞部負責人，發行[[x:観鳥報|觀鳥報]]'],
  ['願望','不錯過任何快門時機（シャッターチャンスを逃さない）'],
  ['固有魔法','不錯過快門時機：總能拍下決定性瞬間，找出隱藏的路線與入口，也能把對象關進照片'],
  ['武器／戰鬥','火箭筒；以相機拍照封印敵人'],
  ['魔女化身','劇中未登場'],
  ['初登場','主線第二部第一章'],
  ['結局','第二部第四章在神濱監獄出口被[[c1023]]擊碎靈魂寶石而死'],
 ],
 'secs':S,'rel':rel,'relAfter':'person'}
json.dump(page,open('/home/user/work/content/pages/c3046.json','w'),ensure_ascii=False,indent=1)
print('ok')
