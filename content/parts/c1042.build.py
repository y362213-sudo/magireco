import json, os
D = '/home/user/work/content/parts/'
def rd(n): return open(D + 'c1042.' + n + '.md', encoding='utf-8').read().strip()
secs = [
    ('overview', '概要', 'p1.overview'),
    ('wish', '來歷與契約', 'p2.wish'),
    ('magic', '能力與性質', 'p3.magic'),
    ('battle', '戰鬥與魔女化身', 'p4.battle'),
    ('story', '經歷', 'p5.story'),
    ('person', '性格與喜好', 'p6.person'),
    ('details', '設定細節', 'p7.details'),
    ('power', '戰力評估', 'p8.power'),
    ('potential', '未現的可能', 'p9.potential'),
    ('notes', '考據筆記', 'p10.notes'),
]
info = [
    ["日文名", "小さなキュゥべえ（劇本說話者欄多寫作玩家自訂名稱的佔位符 userName）"],
    ["名字", "[[c1001]]取的，遊戲中由玩家命名；[[c1010]]叫牠「チビスケ」"],
    ["種族／來歷", "被[[c1015]]、[[c1007]]、[[c1014]]奪走機能後縮小的[[x:キュゥべえ|丘比]]個體；大丘比稱牠是「從我派生的唯一個體」"],
    ["居住", "[[x:神浜市|神濱市]]；第一部初由桃子暫時收養，之後住在[[x:みかづき荘|三日月莊]]"],
    ["與契約的關係", "自己沒有願望，也不能締約；三人的契約讓牠失去機能，並成為收藏憂的存在的[[x:魂の器|容器]]"],
    ["能力", "保存並歸還憂的記憶；像憂一樣感知[[x:キモチ|心魔]]；作為連接憂、彩羽、心魔與[[x:自動浄化システム|自動淨化系統]]的樞紐（ハブ）"],
    ["武器／戰鬥", "不戰鬥；擅長帶路、示警與逃跑"],
    ["魔女化身", "劇中未登場（燈花說沒有感情的丘比不會魔女化）"],
    ["外觀", "體型很小，頭上沒有圓環；表情比普通丘比豐富。普通人看不見"],
    ["叫聲", "モキュ、モッキュ、キュップイ、キュイ、プイッ等，不會說人話"],
    ["初登場", "第一部第1章（彩羽在此之前第一次來神濱時已見過牠）"],
]
rel = json.load(open(D + 'c1042.rel.json', encoding='utf-8'))
page = {
    "id": "c1042",
    "tag": "被奪走機能而縮小的丘比，曾收藏[[c1015]]的存在，後成為[[x:自動浄化システム|自動淨化系統]]的樞紐",
    "alias": "別名：小さなキュゥべえ、小さいキュゥべえ、小QB、チビスケ（桃子）、みかづき荘のキュゥべえ（美雨）、三日月莊的吉祥物",
    "info": info,
    "secs": [{"id": i, "t": t, "md": rd(f)} for i, t, f in secs],
    "rel": rel,
    "relAfter": "person",
}
json.dump(page, open('/home/user/work/content/pages/c1042.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('chars', sum(len(s['md']) for s in page['secs']) + sum(len(r['md']) for r in rel), 'secs', len(page['secs']), 'rel', len(rel))
