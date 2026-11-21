import json
P='/home/user/work/content/parts/'
def r(n): return open(P+n,encoding='utf-8').read().strip()
exec(open(P+'c3018.k.rel.py',encoding='utf-8').read())
page={
 "id":"c3018",
 "tag":"以複製來的[[x:暗示の魔法|暗示]]在神濱散播災厄的「混沌的反派」，[[c1044]]唯一的朋友",
 "alias":"別名：帆奈、帆奈ちゃん（命的叫法）、混沌のヴィラン（自稱）、混沌（丘比語）、謠帆奈（混沌のヴィランのウワサ）",
 "info":[
  ["日文名","更紗 帆奈（さらさ はんな）"],
  ["所屬","與[[c1044]]的二人搭檔（コンビ、相棒）"],
  ["居住／出身","父母死後住在設施，之後失蹤；與命搭檔後期沒有固定住處，每天換空屋過夜"],
  ["家人","[[x:帆奈の父親|父親]]（被刺死）、[[x:帆奈の母親|母親]]（車禍身亡）"],
  ["學校／年齡","學生，學校與年齡劇中未明說；與命不同校"],
  ["願望","讓學校裡惹她煩躁的人從世上消失，只留在她自己的記憶裡（「あたしの記憶以外から全部消し去ってよ！」）"],
  ["固有魔法","[[x:上書きの魔法|覆寫魔法]]：複製他人的魔法化為己用，一次一種；長期持有命的[[x:暗示の魔法|暗示]]，最後複製了移植魔法"],
  ["武器／戰鬥","劇本未描述武器；以暗示定身、奇襲與心理戰為主"],
  ["魔女化身","劇中未登場（她活在自動淨化系統出現之前）"],
  ["結局","生前在被[[c3005]]壓制後親手擊碎靈魂寶石；以謠復活後與命在雪原相依而逝"],
  ["變體","以[[x:ウワサ|謠]]復活的帆奈（混沌のヴィランのウワサ）"],
  ["初登場","活動〈散花愁章〉（〈而後杜鵑花開〉結尾已有未具名的幕後黑手）"],
 ],
 "secs":[
  {"id":"overview","t":"概要","md":r('c3018.a.overview.md')},
  {"id":"wish","t":"願望與契約","md":r('c3018.b.wish.md')},
  {"id":"magic","t":"固有魔法","md":r('c3018.c.magic.md')},
  {"id":"battle","t":"戰鬥與魔女化身","md":r('c3018.d.battle.md')},
  {"id":"story","t":"經歷","md":r('c3018.e.story1.md')+"\n\n"+r('c3018.e.story2.md')+"\n\n"+r('c3018.e.story3.md')},
  {"id":"person","t":"性格與喜好","md":r('c3018.f.person.md')},
  {"id":"details","t":"設定細節","md":r('c3018.g.details.md')},
  {"id":"power","t":"戰力評估","md":r('c3018.h.power.md')},
  {"id":"potential","t":"未現的可能","md":r('c3018.i.potential.md')},
  {"id":"notes","t":"考據筆記","md":r('c3018.j.notes.md')},
 ],
 "rel":REL,
 "relAfter":"person",
}
json.dump(page,open('/home/user/work/content/pages/c3018.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
tot=sum(len(s['md']) for s in page['secs'])+sum(len(x['md']) for x in REL)+len(page['tag'])+sum(len(a[1]) for a in page['info'])
print('chars',tot,'secs',len(page['secs']),'rel',len(REL))
