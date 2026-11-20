import json, os
D='/home/user/work/content/parts/'
def r(n): return open(D+n, encoding='utf-8').read().strip()
exec(open(D+'c1022.rel.py', encoding='utf-8').read())
page = {
 "id": "c1022",
 "tag": "以「能讓我熱中的東西」為願、把一切押在[[c1021]]身上的Promised Blood之「馬」",
 "alias": "別名：ひかる、煌里（結菜早期的叫法）、馬、駄馬（[[c1024]]的叫法）、虎屋町の馬、結菜の懐刀",
 "info": [
  ["日文名", "煌里 ひかる（きらり ひかる）"],
  ["所屬", "[[x:プロミストブラッド|Promised Blood]]，以「馬」的身分侍奉結菜、樹里、青三姊妹；[[x:虎屋町]]（結菜派）成員，〈Crimson Resolve〉中的「虎屋町之馬」。更早屬於[[x:結菜の先輩|結菜的前輩]]的隊伍"],
  ["居住／出身", "[[x:二木市]]，與父母同住"],
  ["學校／年齡", "與結菜同校的國高中一貫學校中等部；角色劇情時為一年級。臥底時自稱13歲"],
  ["家人", "父母（劇中未提兄弟姊妹）"],
  ["願望", "「ひかるに熱中できるものをくれっす！」（給光能讓她熱中的東西）"],
  ["固有魔法", "熱中：大幅提升集中力；主要以召喚群眾的[[x:ひかる軍団|光軍團]]作戰"],
  ["武器／戰鬥", "軍刀。以腳程貼身斬擊，或藏身暗處放出光軍團包圍、奇襲、掩護"],
  ["魔女化身", "劇中未登場"],
  ["外貌", "身高和[[c1023]]差不多，綁馬尾"],
  ["寶物", "結菜送的手帕"],
  ["初登場", "第二部第一章"]
 ],
 "secs": [
  {"id":"overview","t":"概要","md":r('c1022.1.overview.md')},
  {"id":"wish","t":"願望與契約","md":r('c1022.2.wish.md')},
  {"id":"magic","t":"固有魔法","md":r('c1022.3.magic.md')},
  {"id":"battle","t":"戰鬥與魔女化身","md":r('c1022.4.battle.md')},
  {"id":"story","t":"經歷","md":r('c1022.5a.story.md')+'\n\n'+r('c1022.5b.story.md')},
  {"id":"person","t":"性格與喜好","md":r('c1022.6.person.md')},
  {"id":"details","t":"設定細節","md":r('c1022.7.details.md')},
  {"id":"power","t":"戰力評估","md":r('c1022.8.power.md')},
  {"id":"potential","t":"未現的可能","md":r('c1022.9.potential.md')},
  {"id":"notes","t":"考據筆記","md":r('c1022.10.notes.md')},
 ],
 "rel": REL,
 "relAfter": "person"
}
json.dump(page, open('/home/user/work/content/pages/c1022.json','w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('written')
