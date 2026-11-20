import json
P='/home/user/work/content/articles/_parts/puella-historia.'
secs=[('premise','起點：從世界上消失的彩羽',2),('journey','彩羽的過去之旅',2),('collapse','概念崩落：魂在現在，身在過去',2),
('vessel','魂之器：把空間帶著走',2),('rules','回收的規則',2),('rules-trace','見證：概念怎麼回到器裡',3),('rules-line','干涉的界線',3),
('rules-paradox','改了歷史會怎樣',3),('rules-exceptions','例外：歷史早已不是原樣',3),('guide','書中的音夢',2),
('modern','現代組：在神濱撐住彩羽',2),('witch','象徵之魔女：混在回收裡的敵人',2),('finale','終章：Pillar of Tomorrow',2),
('truth','真相與歸來',2),('blank-book','對照：白紙的預言書與正史斷章',2),('reveal','揭露順序',2),('mysteries','未解之謎與推測',2)]
d={'slug':'puella-historia','cat':'world','o':20,'t':'Puella Historia：回收彩羽的旅程',
 's':'魂之器、白紙的預言書與六個時代',
 'lede':'環彩羽在過去之旅中弄丟了自己，世界的淨化系統跟著搖晃。本篇整理神濱的魔法少女怎麼帶著魂之器分赴六個時代把她撿回來：回收的規則、干涉的界線、例外，以及八千代成為未來使者的結局。',
 'intro':open(P+'intro.md').read().strip(),
 'secs':[{'id':i,'t':t,'md':open(P+i+'.md').read().strip(),'lv':lv} for i,t,lv in secs],
 'see':['e-puella-historia','e-concept-of-iroha','e-soul-vessel','e-iroha-book','e-envoy-to-the-future','e-witch-symbol','e-time-paradox',
        'e-blank-prophecy-book','e-seishi-fragments','e-magia-record','e-auto-purification','e-membrane','e-uwasa-kaze-no-dendoushi','e-kasasagi',
        'e-witch-mirrors','e-puella-care',
        'c1001','c1002','c1015','c1007','c1014','c1042','c3043','c1020','c1003','c1004','c1005','c1044','c1045','c1046','c1048','c1049','c1051','c1052','c1053',
        'historical-magical-girls','time-travel-rules','auto-purification','record-cosmology','tart-magica-france','potential-unanswered']}
json.dump(d,open('/home/user/work/content/articles/puella-historia.json','w'),ensure_ascii=False,indent=1)
n=len(d['intro'])+len(d['lede'])+sum(len(s['md']) for s in d['secs'])
print('chars',n,'secs',len(d['secs']))
