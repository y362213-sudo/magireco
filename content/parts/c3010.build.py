import json
P='/home/user/work/content/parts/'
def rd(n): return open(P+'c3010.'+n+'.md',encoding='utf-8').read().strip()
story='\n\n'.join(rd(x) for x in ['5a.story','5b.story','5c.story'])
page={
 "id":"c3010",
 "tag":"水名的自戀模特兒，靠願望把自己改寫成「天生的美少女」，單方面視[[c1002]]為勁敵",
 "alias":"別名：莉愛様（衣美里、鶴乃）、莉愛ちゃん（麻友）、阿見先輩（愛香）、莉愛先輩（明日香、紡）、阿見センパイ（七瀨幸佳）、あみめさん（沙優希）、ドア（玲奈）、21世紀的克麗奧佩脫拉（自我想像的異名）、ゴッド・オブ・カタヌキ",
 "info":[
  ["日文名","阿見 莉愛"],
  ["所屬","[[x:神浜マギアユニオン|神濱Magia聯盟]]（西側）；與[[c3006]]組成二人組，常出入[[x:エミリーのお悩み相談所|衣美里的煩惱諮詢所]]"],
  ["居住／出身","神濱市西側，與母親同住"],
  ["學校／年齡","[[x:水名女学園|水名女學園]]高中部二年級，17 歲"],
  ["職業","時尚模特兒，讀者模特兒出身，後為[[x:BiBi]]本誌模特兒"],
  ["家人","[[x:莉愛の母|母親]]（兼任經紀人）"],
  ["願望","「讓我成為天然的美少女」；過去被改寫成生來就美"],
  ["固有魔法","隱蔽：把特定事物從他人的視野中藏起來"],
  ["武器／戰鬥","高速連擊，必殺技[[x:ベラ・スピーナ]]，決勝台詞「お逝きなさい」；武器劇中未交代"],
  ["魔女化身","劇中未登場"],
  ["外貌","金髮雙馬尾，洋娃娃般的臉孔"],
  ["稱號","夏日女王（臨海學校）、橡實・胡桃大戰胡桃隊代言人"],
  ["初登場","主線第一部第八章"]
 ],
 "secs":[
  {"id":"overview","t":"概要","md":rd('1.overview')},
  {"id":"wish","t":"願望與契約","md":rd('2.wish')},
  {"id":"magic","t":"固有魔法","md":rd('3.magic')},
  {"id":"battle","t":"戰鬥與魔女化身","md":rd('4.battle')},
  {"id":"story","t":"經歷","md":story},
  {"id":"person","t":"性格與喜好","md":rd('6.person')},
  {"id":"details","t":"設定細節","md":rd('7.details')},
  {"id":"power","t":"戰力評估","md":rd('8.power')},
  {"id":"potential","t":"未現的可能","md":rd('9.potential')},
  {"id":"notes","t":"考據筆記","md":rd('10.notes')}
 ],
 "rel":json.load(open(P+'c3010.rel.json',encoding='utf-8')),
 "relAfter":"person"
}
json.dump(page,open('/home/user/work/content/pages/c3010.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(len(page['tag']))
