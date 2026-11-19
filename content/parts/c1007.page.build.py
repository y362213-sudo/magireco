import json, re
D = '/home/user/work/content/parts/'
rd = lambda f: open(D + f, encoding='utf-8').read().strip()
core = json.load(open(D + 'c1007.core.json', encoding='utf-8'))
life = json.load(open(D + 'c1007.life.json', encoding='utf-8'))

def rep(t, o, n, cnt=1):
    assert t.count(o) == cnt, (o[:40], t.count(o))
    return t.replace(o, n)

def secs(md):
    ps = re.split(r'\n(?=### )', '\n' + md.strip())
    return [(p.strip().split('\n')[0][4:], p.strip()) for p in ps if p.strip()]

# ---------- overview ----------
overview = rd('c1007.page.overview.md')

# ---------- wish ----------
wish = rd('c1007.core.wish.md')
wish = rep(wish, '《[[x:魔法少女　その希望と絶望|魔法少女　其希望與絕望]]》', '《[[e-kibou-to-zetsubou|魔法少女 其希望與絕望]]》')

# ---------- magic ----------
magic = rd('c1007.core.magic.md')
magic = rep(magic, '第二部第八章自爆後，燈花和音夢轉化為[[x:ウワサ|謠]]。第十二章兩人',
            '第二部第八章自爆時，音夢用最後的力量造了謠，讓兩人以[[x:ウワサ|謠]]的形態沉睡（經過見「經歷」）。第十二章兩人')

# ---------- battle ----------
battle = rd('c1007.core.battle.md')
battle = rep(battle, ' 在活動〈Christmas String〉裡，她以幽靈般的狀態被傳送到過去，身上是魔法少女的打扮，提議用[[x:テレパシー|心電感應]]對看得見她們的孩子說話，聽起來比較像守護靈。{{src:5120 Christmas String 512010-3|テレパシーを使えば　守護霊らしく聞こえるんじゃないかにゃー？}}', '')
battle += ' 至於活動〈Christmas String〉裡她以旁人看不見、身穿魔法少女服裝的狀態回到過去，還用心靈感應假裝守護靈。那是第一部之後、她還有肉身時被一本來歷不明的日記帶進去的狀態，不屬於謠的能力（經過見「經歷」）。'

# ---------- power / potential ----------
power = rd('c1007.core.power.md')
power = power.replace('占盡', '佔盡')
potential = rd('c1007.core.potential.md')

# ---------- person / details ----------
person = rd('c1007.life.person.md')
details = rd('c1007.life.details.md')
details = rep(details, '- 出院後就讀[[x:聖リリアンナ学園|聖莉莉安娜學園]]{{src:3059',
              '- 據憂說，出院後就讀[[x:聖リリアンナ学園|聖莉莉安娜學園]]，憂還說那所學校很難考{{src:3059')
details = rep(details, '- 第一部第六章她準備紅茶和蛋糕表示沒有敵意，說最近正跟一位很會做點心的人學做甜點{{src:1016-06 第一部第六章 101603-1|最近、お菓子作りが上手な人に教えてもらってるんだよー}}。',
              '- 第一部第六章她準備紅茶和蛋糕表示沒有敵意，說最近正跟一位很會做點心的人學做甜點{{src:1016-06 第一部第六章 101603-1|最近、お菓子作りが上手な人に教えてもらってるんだよー}}；這個人是誰，文本沒有交代。')
# 與「經歷」重複的條目
for line in [
    '- 在〈七彩夏日繪〉裡跑去迷路兒童中心借廣播找美冬，廣播裡還堅持自己不是迷路；音夢看穿她是為了把美冬叫過來，美冬也馬上趕到{{src:5170 七彩夏日繪～筆記中記錄的日常～ 517002-2|灯花…みふゆを呼びつけるために迷子センターに駆け込んだね…}}。\n',
    '- 在〈常夜之國的叛亂者〉裡出現的冒牌燈花，仍帶「にゃ」語尾、自稱「わたくし」，模仿得很像{{src:5065 常夜之國的叛亂者～魔法少女貞德～ 506501-3|どうしたのかにゃー？}}。\n',
    '- 鶴乃在〈御魂的特訓 謠鶴乃篇〉講的紙芝居續篇裡，「旅之大賢者」笑聲是「くふふ」、自稱「わたくし」，口吻和燈花一致{{src:5026 御魂的特訓 謠鶴乃篇 502601-3|くふふっよく、わたくしを見つけたねー！}}。\n',
]:
    details = rep(details, line, '')
details = rep(details, '- 〈Paradise Shift〉結尾，她和音夢為了替彩羽與憂報仇而戲弄眾人，被十七夜「灸を据え」之後一直喊屁股痛，想做一個整美冬的謠來報復；音夢拒絕，還挖苦她',
              '- 〈Paradise Shift〉結尾她挨了打、想做一個整美冬的謠來報復（經過見「經歷」），音夢拒絕時還挖苦她')
details = rep(details, '院內學級的聖誕會上，她說要請真正的聖誕老人來，結果扮成聖誕老人的是父親；她不認這個「冒牌聖誕老人」，父親改說請來了真正的馴鹿，她看著窗外那頭穿布偶裝的馴鹿，推論兩足步行、違反自然法則，所以一定是聖誕老人的隨從{{src:1107 燈花・音夢（聖夜ver.）・角色劇情 311073-3|二足歩行だし、自然の摂理に反する特殊な存在なんだから}}。',
              '院內學級聖誕會上父親扮聖誕老人、安排「真正的馴鹿」的經過見「經歷」。')

# ---------- notes ----------
cn = dict(secs(rd('c1007.core.notes.md')))
ln = dict(secs(rd('c1007.life.notes.md')))
sheat = cn['「シェアト」']
sheat = rep(sheat, 'シェアト（Scheat）是飛馬座 β 星的名稱，這是遊戲外的天文常識，她為什麼選這顆星，劇中沒有答案。', '')
sheat2 = ln['「シェアト」的第二次出現'].split('\n', 1)[1].strip()
sheat2 = rep(sheat2, '燈花在角色劇情結尾說彩羽是「シェアト」，卻不肯解釋。第二部第七章這個詞又出現一次。', '第二部第七章這個詞又出現一次。')
sheat = sheat + '\n\n' + sheat2
anime = cn['動畫版的設定差異'] + '\n\n' + '[[c1043]]的角色劇情裡，那個世界的燈花在只有魔法少女看得見的影片中演說，號召魔法少女到神濱集合 {{src:1043 黑江・角色劇情 310433-4|魔法少女よ！神浜に集え！}}，宣稱瑪吉斯將以魔女化身系統改變命運，不必再怕魔女、也不必再搶悲嘆之種，[[c1016]]看了演說後說「真是了不起的孩子」。依照動畫版劇情改編的角色劇情裡，燈花在記憶博物館先以座學形式快速講完魔法少女的真相，再用謠的力量讓眾人進入過去的場景做體驗學習 {{src:1303 謠鶴乃（動畫ver.）・角色劇情 313032-3|座学形式の講義のあとはうわさの力を使った体験学習}}；她不記得彩羽，自稱瑪吉斯之一，彩羽卻覺得她雖然嘴有點壞，並不是會做壞事的孩子 {{src:1501 環彩羽（動畫ver.）・角色劇情 315012-4}}。'
mystery = ln['沒有答案的小謎']
mystery = rep(mystery, '- 第一部第六章她說最近跟一位很會做點心的人學做甜點{{src:1016-06 第一部第六章 101603-1|最近、お菓子作りが上手な人に教えてもらってるんだよー}}，文本沒有交代這個人是誰。\n', '')
notes_order = [
    cn['契約記憶的兩個版本'], cn['第九章與第十章對初遇丘比的說法不同'], ln['瑪吉斯時期的自述要打折扣'],
    cn['護理師唱的歌'], sheat, ln['預言成真的一句話'], cn['「不是會成為魔法少女的命運」'], cn['病與痊癒'],
    ln['「堂姊妹」還是「表姊妹」'], ln['同一場鬧脾氣的兩個視角'], anime, cn['是誰把魔女聚到神濱'], cn['父親與靈魂寶石'], mystery,
]
notes = '\n\n'.join(notes_order)

story = rd('c1007.page.story.md')

# ---------- 用字修正 ----------
wish = wish.replace('這份執念的來源', '這份執著的來源').replace('宇宙的秘密', '宇宙的祕密')
details = details.replace('結尾她挨了打、', '結尾她被打了屁股、')
story = story.replace('〈未来への装関関係～', '〈未來への裝関関係～')
alias = core['alias']
for n in ['灯花ちゃん', '灯花様', '里見さん', '天才の灯花ちゃん', 'ブレインマギウス', 'クイーン灯花ちゃん', '神浜ブレイン']:
    alias = re.sub(r'(?<=[、：])' + n + r'(?=（)', '「' + n + '」', alias)
info = [list(r) for r in core['info']]
for r in info:
    if r[0] == '日文名': r[1] = '「里見 灯花（さとみ とうか）」'

secs_out = [
    {"id": "overview", "t": "概要", "md": overview},
    {"id": "wish", "t": "願望與契約", "md": wish},
    {"id": "magic", "t": "固有魔法", "md": magic},
    {"id": "battle", "t": "戰鬥與魔女化身", "md": battle},
    {"id": "story", "t": "經歷", "md": story},
    {"id": "person", "t": "性格與喜好", "md": person},
    {"id": "details", "t": "設定細節", "md": details},
    {"id": "power", "t": "戰力評估", "md": power},
    {"id": "potential", "t": "未現的可能", "md": potential},
    {"id": "notes", "t": "考據筆記", "md": notes},
]

rel = json.load(open(D + 'c1007.page.rel_extra.json', encoding='utf-8'))
rel = life['rel'] + rel

page = {"id": "c1007", "tag": core['tag'], "alias": alias, "info": info, "secs": secs_out, "rel": rel, "relAfter": "person"}

def fix(o):
    if isinstance(o, str):
        o = o.replace('伊布', '夏娃')
        o = re.sub(r'(\{\{src:[^}|]*?\d{6}-\d+)_[A-Za-z0-9]{5}', r'\1', o)
        return o
    if isinstance(o, list): return [fix(x) for x in o]
    if isinstance(o, dict): return {k: fix(v) for k, v in o.items()}
    return o
page = fix(page)
out = '/home/user/work/content/pages/c1007.json'
json.dump(page, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.load(open(out, encoding='utf-8'))
print('ok', sum(len(s['md']) for s in page['secs']))
