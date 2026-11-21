import json
P='/home/user/work/content/parts/'
def rd(n): return open(P+'c3011.'+n+'.md',encoding='utf-8').read().strip()
story='\n\n'.join(rd(x) for x in ['5a.story','5b.story','5c.story'])
page={
 "id":"c3011",
 "tag":"古書店[[x:夏目書房]]的獨生女，為取回被燒毀的家而簽約，以「再現」支援[[c3005]]小隊",
 "alias":"別名：かこさん（七香等人）、かこちゃん（圓、木乃美、楓等人）、かこ（菲莉希亞、菖蒲、美雨）、夏目書房的女孩、古本屋的女孩（楓）、麵類大好き少女（七香所取）、未來的責任編輯（海香）",
 "info":[
  ["日文名","夏目 かこ"],
  ["所屬","[[x:常盤ななかのチーム|常盤七香小隊]]（「盟約」）；未加入[[x:神浜マギアユニオン|神濱Magia聯盟]]；常在[[x:ブロッサム|花店Blossom]]幫忙"],
  ["居住／出身","神濱市，家住[[x:参京区|參京區]]一帶，與[[c3028]]家相近"],
  ["學校／年齡","國中生，13 歲；與[[c3015]]同校（校名未提）"],
  ["家人","[[x:かこの父|父親]]（夏目書房店主）、母親（國中國文老師）；獨生女"],
  ["願望","「取回家人的笑容，取回以前那樣的夏目書房」；燒毀的家與書店恢復原狀"],
  ["固有魔法","再現：重現某地發生過的事，或重現他人魔法的效果，上限是自身能力"],
  ["武器／戰鬥","劇本未描寫武器與招式；多擔任支援、牽制與調查"],
  ["魔女化身","劇中未登場；曾夢見身體裡跑出把書切碎的怪物"],
  ["興趣","讀書、巡訪各地舊書店、到處吃拉麵、插花"],
  ["夢想","當編輯、自己寫書、繼承夏目書房"],
  ["初登場","主線第一部第八章（時序上的初次登場為她自己的角色劇情）"]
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
 "rel":json.load(open(P+'c3011.rel.json',encoding='utf-8')),
 "relAfter":"person"
}
json.dump(page,open('/home/user/work/content/pages/c3011.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(len(page['tag']))
