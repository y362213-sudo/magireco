import json
P='/home/user/work/content/articles/_parts/connect-and-magia.'
secs=[('terms','劇本裡的「連結」與「Magia」',2),('bond','第一次聯手與四人的錘子',2),('focus','合射、合擊與一點突破',2),('arrow','眾人合力的一矢',2),('chain','能力連攜',2),('mito','相野未都的心靈連結',2),('heart-others','其他心意相通的例子',3),('same-magic','同一種魔法才能合體',2),('flute','笛花共鳴的限制',2),('magia','必殺技的名字與規模',2),('hope','跨越時間的託付',2),('anime','動畫ver.的連結',2),('gag','搞笑活動裡的連結',2),('rules','規律總表',2),('reveal','揭露的順序',2),('mysteries','未解之謎與推測',2)]
rd=lambda k: open(P+k+'.md',encoding='utf-8').read().strip()
d={'slug':'connect-and-magia','cat':'systems','o':14,'t':'連結、Magia 與合體技','s':'魔法少女如何把彼此的力量疊在一起',
 'lede':'遊戲裡的「連結」與「Magia」在劇本裡幾乎不被提起，魔法少女們卻一次又一次把力量疊在一起。本篇整理她們怎麼交出魔力、怎麼對齊心意、什麼樣的兩個人才能合成一招，以及這些合作的代價。',
 'intro':rd('intro'),
 'secs':[{'id':i,'t':t,'md':rd(i),'lv':lv} for i,t,lv in secs],
 'see':['e-connect','e-arrow-made-by-everyone','e-flute-flower-resonance','e-mito-heart-link','e-ouka','e-meigen','e-assault-paranoia','e-tiro-finale','e-two-platoon-attack','e-episodio-incrocio','e-jubey','e-mysterious-feathers','e-uwasa-zekkou-rule',
  'c1001','c1002','c1003','c1005','c1006','c1007','c1015','c1018','c1019','c2001','c2002','c2005','c3015','c4031','c4036','c4012','c4013',
  'uwasa-rules','uwasa-fusion-and-holy','time-magic','scene0','kimochi','magic-interactions','innate-magic-rules','memory-and-inheritance','potential-combos','potential-unanswered']}
json.dump(d,open('/home/user/work/content/articles/connect-and-magia.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(sum(len(s['md']) for s in d['secs'])+len(d['intro']))
