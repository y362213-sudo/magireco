import json,glob,os
P='/home/user/work/content/parts/'
def rd(n): return open(P+f'c3038.{n}.md').read().strip()
secs=[("overview","概要","1.overview"),("wish","願望與契約","2.wish"),("magic","固有魔法","3.magic"),("battle","戰鬥與魔女化身","4.battle"),("story","經歷","5.story"),("person","性格與喜好","6.person"),("details","設定細節","7.details"),("power","戰力評估","8.power"),("potential","未現的可能","9.potential"),("notes","考據筆記","10.notes")]
page={
 "id":"c3038",
 "tag":"[[x:歴史研究部|歷史研究部]]部長，業餘史家；願望促成古墳發掘，魔法能把失去的事物「[[x:復元]]」",
 "alias":"別名：古町、古町學姊、みくらさん（月木彥人格的稱呼）",
 "info":[
  ["日文名","古町 みくら"],
  ["所屬","[[x:工匠学舎|工匠學舍]]歷史研究部部長；未加入任何魔法少女組織"],
  ["居住／出身","家在神濱隔壁的城鎮，搭電車越境通學；家族出身神濱"],
  ["學校／年齡","工匠學舍高中部二年級（另有一處劇本說是中等部）"],
  ["身高","172公分"],
  ["願望","「實現古墳的發掘，感受被歷史埋沒的人們的氣息」（古墳の発掘を実現させたい　歴史に埋もれた人々の息吹を感じたい）"],
  ["固有魔法","尋找時就會「發現」埋沒的史料；柊音夢推定其本質是把失去的事物復元成真品"],
  ["武器／戰鬥","劇本未描述武器；隊上負責觀察敵情"],
  ["魔女化身","劇中未登場"],
  ["弱點","極度害怕刀刃（小學時被持刀綁架）"],
  ["外貌","戴眼鏡，沒有眼鏡就完全看不見"],
  ["初登場","角色劇情〈古町美倉・角色劇情〉與活動〈忘卻之圓舞曲永遠沉睡着〉"]
 ],
 "secs":[{"id":i,"t":t,"md":rd(f)} for i,t,f in secs],
 "rel":json.load(open(P+'c3038.rel.json')),
 "relAfter":"person"
}
json.dump(page,open('/home/user/work/content/pages/c3038.json','w'),ensure_ascii=False,indent=1)
print('built')
