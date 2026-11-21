import json
P='/home/user/work/content/parts/'
exec(open(P+'c1133.rel.py').read())
secs=[('overview','概要','1.overview'),('wish','由來：諦念與心魔的同調','2.wish'),('magic','能力與狀態','3.magic'),('battle','戰鬥與魔女化身','4.battle'),('story','經歷','5.story'),('person','性格與喜好','6.person'),('details','設定細節','7.details'),('power','戰力評估','8.power'),('potential','未現的可能','9.potential'),('notes','考據筆記','10.notes')]
page={"id":"c1133",
"tag":"[[c1033]]與全部八個[[x:キモチ|心魔]]同調、決意讓所有魔法少女安樂死的型態",
"alias":"別名：氷室ラビ（キモチver.）",
"info":[["日文名","氷室 ラビ（キモチver.）"],["本體","[[c1033]]"],
["成因","系統外的魔法少女全數倒下，拉比重陷[[x:諦念]]；彩羽手環上的八個心魔與她的諦念同調，移到她的手臂上"],
["登場時期","主線第二部第十一章，決戰當天的自動淨化系統內部"],
["目的","奪取[[x:自動浄化システム|自動淨化系統]]，以被膜包住世界，再用回收之力吸走所有魔法少女的一切"],
["能力","八個心魔的龐大魔力；輕觸即重傷彩羽，瞳合對她無效"],
["武器／戰鬥","迴力鏢（與本體相同）"],
["魔女化身","劇中未登場"],
["結束","彩羽、憂與小丘比連進她的內心，彩羽承接全部心魔，拉比回心轉意"],
["初登場","〈第二部 第十一章〉；卡片角色劇情為〈冰室拉比（心魔ver.）・角色劇情〉"]],
"secs":[{"id":i,"t":t,"md":open(P+'c1133.'+f+'.md').read().strip()} for i,t,f in secs],
"rel":rel,"relAfter":"person"}
json.dump(page,open('/home/user/work/content/pages/c1133.json','w'),ensure_ascii=False,indent=1)
