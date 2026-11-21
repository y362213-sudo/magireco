import json
P='/home/user/work/content/parts/'
def rd(n): return open(P+f'c1052.{n}.md').read().strip()
secs=[("overview","概要","1.overview"),("wish","願望與契約","2.wish"),("magic","固有魔法","3.magic"),("battle","戰鬥與魔女化身","4.battle"),("story","經歷","5.story"),("person","性格與喜好","6.person"),("details","設定細節","7.details"),("power","戰力評估","8.power"),("potential","未現的可能","9.potential"),("notes","考據筆記","10.notes")]
page={
 "id":"c1052",
 "tag":"三世紀[[x:邪馬台国|邪馬台國]]女王[[x:ヒミコ|卑彌呼]]的女兒與後繼者，被喚作「祟り神之子」卻不對世界絕望的少女",
 "alias":"別名：姬御子、次代卑彌呼、台與大人（トヨ様）",
 "info":[
  ["日文名","トヨ"],
  ["時代","三世紀的倭國（[[x:Puella Historia]]）"],
  ["所屬","邪馬台國；卑彌呼的後繼者候補，卑彌呼死後宣布繼位"],
  ["居住／出身","在偏遠的「離れ里」由祖父母撫養長大，成為候補後住在邪馬台國的主祭殿一帶"],
  ["家人","母親卑彌呼、父親[[x:狗奴国|狗奴國]]男王[[x:ククチヒコ|久久智彥]]、叔父（卑彌呼的弟弟）、養育她的祖父母"],
  ["願望","「願我能變得像母親一樣」（かかさまのよーに、なれますよーに）"],
  ["固有魔法","文本未命名；契約後出現治癒舊傷的鬼道，並能「把需要的人召到身邊」"],
  ["武器／戰鬥","劇本未描述武器與招式；契約當天即祓除帶著大量使魔的魔女"],
  ["魔女化身","劇中未登場"],
  ["魔法少女服","她向村民稱之為「從天上授予的衣裳」"],
  ["特長","[[x:鬼道]]（占卜、醫療、天候、治水）、找竹筍"],
  ["初登場","活動〈Puella Historia 邪馬臺國的後嗣篇〉"]
 ],
 "secs":[{"id":i,"t":t,"md":rd(f)} for i,t,f in secs],
 "rel":json.load(open(P+'c1052.rel.json')),
 "relAfter":"person"
}
json.dump(page,open('/home/user/work/content/pages/c1052.json','w'),ensure_ascii=False,indent=1)
print('built')
