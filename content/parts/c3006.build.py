import json, os
P='/home/user/work/content/parts/'
def rd(n): return open(P+n,encoding='utf-8').read().strip()
ns={}; exec(open(P+'c3006.11.rel.py',encoding='utf-8').read(), ns)
page={
 "id":"c3006",
 "tag":"在商店街開設[[x:エミリーのお悩み相談所|煩惱諮詢所]]的13歲辣妹魔法少女，人稱エミリー，靠直覺與氣勢替人解開心結",
 "alias":"別名：エミリー、えみりん（梨花）、エミリー先生（鶴乃）、エミリーちゃん（晶等）、えみり",
 "info":[
  ["日文名","木崎 衣美里（えみり）"],
  ["所屬","[[x:エミリーのお悩み相談所]]主持人；與[[c3010]]組成二人組；參與[[e-kamihama-magia-union|神濱Magia聯盟]]"],
  ["學校／年齡","國中生，13歲；身高154公分（校名劇中未提）"],
  ["家人","父親（她叫「パパン」）、母親（「ママン」）"],
  ["願望","「想成為小惡魔」，起因是憧憬鄰居的大姊姊、想接近她（本人事後自述）"],
  ["固有魔法","劇中未命名；以「為了接近大姊姊而得到的魅力」吸引對手注意，另有幻惑、刷新心情的用例"],
  ["武器／戰鬥","武器劇中未描寫；擅長牽制、支援與憑直覺的臨場判斷"],
  ["魔女化身","劇中未命名；她自己形容為「有點噁心的怪物」，象徵永遠追尋心跳的心（〈御魂的特訓 衣美里篇〉）"],
  ["初登場","主線第一部第八章"],
 ],
 "secs":[
  {"id":"overview","t":"概要","md":rd('c3006.1.overview.md')},
  {"id":"wish","t":"願望與契約","md":rd('c3006.2.wish.md')},
  {"id":"magic","t":"固有魔法","md":rd('c3006.3.magic.md')},
  {"id":"battle","t":"戰鬥與魔女化身","md":rd('c3006.4.battle.md')},
  {"id":"story","t":"經歷","md":rd('c3006.5a.story.md')+"\n\n"+rd('c3006.5b.story.md')},
  {"id":"person","t":"性格與喜好","md":rd('c3006.6.person.md')},
  {"id":"details","t":"設定細節","md":rd('c3006.7.details.md')},
  {"id":"power","t":"戰力評估","md":rd('c3006.8.power.md')},
  {"id":"potential","t":"未現的可能","md":rd('c3006.9.potential.md')},
  {"id":"notes","t":"考據筆記","md":rd('c3006.10.notes.md')},
 ],
 "rel":[{"to":a,"ty":b,"md":c} for a,b,c in ns['REL']],
 "relAfter":"person"
}
json.dump(page,open('/home/user/work/content/pages/c3006.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
