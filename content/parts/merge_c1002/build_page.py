import json, re, collections, subprocess, sys
P = '/home/user/work/content/parts/'
M = P + 'merge_c1002/'
subprocess.run([sys.executable, M + 'build_story.py'], check=True, capture_output=True)

core = json.load(open(P + 'c1002.core.json'))
person = json.load(open(P + 'c1002.person.json'))
relp = json.load(open(P + 'c1002.rel.json'))
story_md = open(M + 'story.md').read()

def R(t, old, new):
    assert t.count(old) == 1, ('COUNT', t.count(old), old[:70])
    return t.replace(old, new)

csec = {s['id']: s for s in core['secs']}
psec = {s['id']: s for s in person['secs']}

# ---------------- overview ----------------
overview = (
'七海八千代是[[x:神浜市]]資歷最深的魔法少女，也是寄宿公寓改成的大宅[[x:みかづき荘|三日月莊]]的家主。她十九歲，一邊念大學、一邊當雜誌模特兒。從小學六年級和[[x:キュゥべえ|丘比]]簽約算起，她已經戰鬥了七年，其他魔法少女稱她「神濱最古參」，她本人卻嫌這個稱呼聽起來像上了年紀。{{src:1018-08 第I部第8章 101802-19|伊達に７年も魔法少女として戦ってきたわけじゃないし}}在故事裡，她先是擋在主角[[c1001]]面前的冷淡老手，後來成了彩羽的同居人、戰友與家人，最後成了替逝去的魔法少女把希望帶往未來的人。\n\n'
'第一部開頭，她輕易擊敗剛到神濱的彩羽，想把沒有實力的外地人趕出城，也想消滅來歷不明的[[c1042]]。這份冷淡有它的來由。她當年許下的願望是「想以隊長身分活下去」，而她的隊友[[c3049]]與[[c3037]]先後為了保護她而死，梅露還在她眼前魔女化。她因此認定自己的願望會讓身邊的人替她去死，從此推開所有同伴；摯友[[c1006]]也離開她，加入了[[x:マギウスの翼|瑪吉斯之翼]]。第一部第六章，她向彩羽宣告解散隊伍，彩羽卻獨自打倒謠，證明自己不會因她而死，並宣告由自己接任隊長。{{src:1016-06 第I部第6章 101606-8|これからは…私がリーダーになります！}}'
'第一部最終章迎戰[[x:ワルプルギスの夜|瓦爾普吉斯之夜]]時，她在體內聽見亡友的呼喚，終於明白自己的固有魔法是「繼承魔法少女的希望」。她過去以為的「犧牲他人來生存」，其實是逝者把希望託付給她。她承接全體魔法少女的魔力，和彩羽一起射出擊倒瓦爾普吉斯之夜的一矢。{{src:1020-10 第I部第10章 102005-11|私の固有魔法は、魔法少女の“希望を受け継ぐ”力}}\n\n'
'第二部裡，她是[[x:神浜マギアユニオン|神濱Magia聯盟]]的核心人物。她帶隊和二木市的[[x:プロミストブラッド|Promised Blood]]周旋，主持各陣營在龍真館的和解大會，又冒著被事務所解約的風險上直播節目，替學生的連署發聲。{{src:1031-21 第II部第10章 103103-14|もう、東西のことで泣いている友人を見ていたくはないんです}}第二部結局，彩羽為了把眾人從謠變回魔法少女、擴張[[x:自動浄化システム|自動淨化系統]]，從她身邊消失。到了 [[x:Puella Historia]] 篇，她為了救彩羽穿過鏡子回到過去，在各個時代出現在絕望的魔法少女面前，成為流傳後世的「未來的使者」傳說，再帶著千年來魔法少女臨終託付的希望回到現代，一擊消滅魔女。{{src:5198 Puella Historia Pillar of Tomorrow 519810-1|その時、私を想い出して必ず未来へ連れていくから}}\n\n'
'故事的最後，彩羽、[[c1015|憂]]、[[c1007|燈花]]、[[c1014|音夢]]四人離開了這個世界。八千代把她們留下的東西送到各自的家人手上，替自己定下宣揚彩羽們留下的希望的使命，並發誓繼承彩羽的希望，戰到世上不再有魔女。{{src:6463 心是一年一萬年 646301-10|この世界から魔女がいなくなるまで戦うわ}}加奈惠臨終時請她「帶我去未來」，她走過整部故事，成了把無數魔法少女的希望帶往未來的人。她的故事從自認活著是因為別人死去，走到替逝去的人延續希望，正好扣住魔法紀錄最核心的主題之一，也就是願望與希望如何在魔法少女之間傳承。'
)

# ---------------- wish ----------------
wish = csec['wish']['md']
wish = R(wish, '八千代的父母是經常調職的轉勤族。她小時候跟著父母跑遍日本各地，一直轉學，很難交到朋友。開始做模特兒以後工作越來越忙，她便被送到模特兒事務所所在的神濱，寄住在祖母經營的寄宿公寓[[x:みかづき荘]]。',
             '八千代小時候跟著經常調職的父母在日本各地轉學，開始做模特兒後被送到模特兒事務所所在的神濱，寄住在祖母經營的寄宿公寓[[x:みかづき荘]]（童年見「經歷」）。')
wish = R(wish, '小學六年級的八千代是一支五人[[e-yachiyo-model-unit|模特兒組合]]的成員。', '小學六年級的八千代是一支五人的次世代[[e-yachiyo-model-unit|模特兒組合]]的成員。')

# ---------------- magic ----------------
magic = csec['magic']['md']
magic = R(magic, '[[c1001]]消失後，八千代在卡片劇情〈七海八千代（歷史ver.）〉裡想過一個危險的計畫。她打算請與彩羽同在的[[x:鏡の魔女]]做一面通往過去的鏡子，回到過去阻止彩羽犧牲，最壞的情況就由自己取得足以代替彩羽的力量。',
              '[[c1001]]消失後，八千代在卡片劇情〈七海八千代（歷史ver.）〉裡計畫請與彩羽同在的[[x:鏡の魔女]]做一面通往過去的鏡子，回到過去阻止彩羽犧牲，最壞的情況就由自己取得足以代替彩羽的力量（經過見「經歷」）。')

# ---------------- battle ----------------
battle = csec['battle']['md']
battle = R(battle, '劇中未登場。在目前的劇本裡，八千代從沒放出自己的[[x:ドッペル|魔女化身]]，文本也沒有提到它的名字或外觀。',
               '劇中未登場。劇本從沒描寫過八千代的[[x:ドッペル|魔女化身]]，文本也沒有提到它的名字或外觀。唯一可能的例外在第二部第十二章最初的時間線，鶴乃說三日月莊眾人「也在放出魔女化身的狀態下被操控」，八千代或許也在其中，但劇本沒有描寫她本人的魔女化身。{{src:1033-23 第II部第12章 103303-12|わたしたちもドッペルを出して操られてるし…}}')

# ---------------- notes ----------------
cnotes = csec['notes']['md']
cnotes = R(cnotes, '八千代是みかづき荘的核心成員，在目前的劇本裡卻從未放出魔女化身。',
               '八千代是みかづき荘的核心成員，劇本裡卻從沒出現描寫她本人魔女化身的場面（第二部第十二章最初時間線的情形見「戰鬥與魔女化身」）。')
def split_h3(md):
    out = collections.OrderedDict()
    for chunk in re.split(r'(?m)^(?=### )', md.strip()):
        if not chunk.strip(): continue
        h = chunk.split('\n', 1)[0][4:].strip()
        out[h] = chunk.strip()
    return out
cn = split_h3(cnotes)
pn = split_h3(psec['notes']['md'])
order = [('c', '出身的兩種說法'), ('c', '資歷與年齡'), ('p', '用稱呼判斷故事的時間點'), ('c', '固有魔法的三種說法'),
         ('c', '加奈惠的遺言與未來的使者'), ('p', '沒說明的「變強方法」'), ('c', '從沒登場的魔女化身'), ('p', '甜甜圈是怎麼識破的'),
         ('p', '演技能力的說法前後不一'), ('p', '前偶像的經歷'), ('p', '十四歲時喜歡的人'), ('p', '「下宿時代」指的是什麼'),
         ('p', 'IF 世界與她的夢想'), ('c', '劇本的說話者標記'), ('c', '名字'), ('c', '譯名')]
assert len(order) == len(cn) + len(pn), (list(cn), list(pn))
notes = '\n\n'.join((cn if w == 'c' else pn)[h] for w, h in order)

# ---------------- details ----------------
details = psec['details']['md']
details = R(details, '- 出差的父親曾經沒吃午飯，偷偷溜來看她拍攝。小學某年聖誕節，她向祖母學編織，替父母織了圍巾；那天大雪癱瘓交通，父母的部門被叫去補救，取消了好不容易請到的假。她在電話裡忍著不哭，以免父母丟下工作趕來{{src:1402 七海八千代（童話ver.）・角色劇情 314022-4|（泣いたら、きっとお仕事放り出して来ちゃうから…）}}。她覺得自己的圍巾太寒酸，藏進時光膠囊沒有送出。母親說祖母過世後一直很擔心她。',
                 '- 出差的父親曾經沒吃午飯，偷偷溜來看她拍攝。小學某年聖誕節她替父母織的雪花圍巾，因為父母臨時不能來而藏進時光膠囊，多年後才交到父母手上（經過見「經歷」）{{src:1402 七海八千代（童話ver.）・角色劇情 314022-4|（泣いたら、きっとお仕事放り出して来ちゃうから…）}}。母親說祖母過世後一直很擔心她。')
details = R(details, '楓說她穿制服像高中生背小學書包。',
                 '楓說她穿制服像高中生背小學書包。這次試穿正好被回家的彩羽撞見，彩羽稱讚很適合，還說想穿同樣的制服一起上學，她覺得那些苦澀回憶都被彩羽救贖了{{src:1002 七海八千代服裝劇情 710021-1|だけど今日、私はとても救われた気がする}}；這段記憶後來在御魂替她調整時被看見{{src:1017 八雲御魂服裝劇情 710171-1|整理してて出てきた高校時代の制服を着てみたこと}}。')
details = R(details, '- 熬夜後的味噌湯格外好喝，她說這是「熬夜後的小小奢侈」{{src:1002 七海八千代・服裝劇情 710025-1|徹夜明けのちょっとした贅沢ね}}。',
                 '- 為報告熬夜後的早上，彩羽和憂替她重熱味噌湯，還特地晚一點才烤她那份魚；她覺得味噌湯比平常更好喝，說這是「徹夜後的小小奢侈」{{src:1002 七海八千代・服裝劇情 710025-1|徹夜明けのちょっとした贅沢ね}}。')
details = R(details, '可見她在商店街以精明購物出名{{src:5136 那由他小姐家的和平日常 513610-1|さすが第２の七海やちよまいどあり！}}。',
                 '可見她在商店街以精明購物出名{{src:5136 那由他小姐家的和平日常 513610-1|さすが第２の七海やちよまいどあり！}}。她本人聽說這個傳聞時很害怕，不知道商店街的人平常怎麼看她{{src:1137 那由他·御影（聖誕ver.）角色劇情 311372-2|噂を聞いたときは怖かったわよ}}。')
extra = '''**服裝劇情與短篇裡的日常**
- 即將滿二十歲時，她穿晴れ著拍成人式的預拍照，嚇唬捨不得長大的鶴乃說「妳也一天一小時一分一秒在靠近」{{src:1002 七海八千代服裝劇情 710022-1|1日1時間1分1秒！どんどん近づいてるわよ！}}。
- 看完怪談節目，她冷靜解釋窗響是風、燈閃是燈管壽命，又從地上的影子識破菲莉希亞的惡作劇，但被不明物體碰到腳時照樣尖叫，最後還在自問「亡靈不存在……對吧？」{{src:1002 七海八千代服裝劇情 710024-1|当然よ床にあなたの影が映ってるもの}}
- 年末晴れ著拍攝時，她以低價買下晴れ著，新年送給菲莉希亞和莎奈{{src:1004 二葉莎奈服裝劇情 710043-1|そのときに安く買い取らせてもらったの}}；也曾親手替御魂穿振袖、借她小物，說新年也可以到家裡讓她幫忙穿{{src:1117 八雲御魂（晴着ver.）角色劇情 311173-2|うちに来てくれればお正月も私が着付けてあげるわ}}。
- 發現莎奈倒在地上沒有反應，她冷靜確認無外傷、呼吸穩定，事後說能專注到忘我是好事，但要先愛惜自己，看到她倒地時心臟差點停了{{src:1004 二葉莎奈服裝劇情 710045-1|心臓が止まるかと思ったんだから}}。
- 工作晚歸沒卸妝就睡著，醒來看到菲莉希亞留下的「卸妝妖精」紙條，便自己卸妝、把菲莉希亞抱上床，隔天配合說是妖精幹的，還感嘆這孩子「原本是暴躁的傭兵」{{src:1005 深月菲莉希亞服裝劇情 710055-1|元は暴れん坊の傭兵だったのに}}。
- 聽到菲莉希亞和[[c3028|菖蒲]]、[[c3011|佳子]]計畫熬夜，她本想放水一天，假裝巡房時大聲說大家都乖乖睡了{{src:1005 深月菲莉希亞服裝劇情 710056-1|今日くらいは大目に見てあげるつもりだったのに}}；萬聖節舞台劇後菲莉希亞不肯脫牛裝，她採納鶴乃的計策，說要替「牛」準備牧草。
- 陪美冬去租借服裝店挑聖誕裝，故意讓她試樸素、長裙、迷你兔女郎、蘿莉塔各種款式，再以專業角度選出最適合的一套，並承認中途其實玩得很開心{{src:1006 梓美冬服裝劇情 710063-1|途中から少し楽しんでいたことは内緒ね}}。
- 在加奈惠的服裝劇情裡，她在萬聖節的世界被梅露和加奈惠討糖，拿不出來，被梅露用力拍背；加奈惠也藉著拍背傳達了「妳們兩個一定沒問題」等訊息，她說這是「真是不得了的惡作劇」{{src:3049 雪野加奈惠服裝劇情 730491-1|とんでもないいたずらだったわ…}}。
- 她向[[c1017]]道歉時說菲莉希亞惹出的問題「原本是從我們家開始的」{{src:1017 八雲御魂角色劇情 310173-1|元はといえば、ウチから始まった問題なんだから}}。
- 她和[[c1042]]相處久了，常忘記牠是丘比，還聽得懂「モッキュー」是在說餅乾{{src:1042 小丘比角色劇情 310423-1|起きてなかったら朝ごはん抜きだったわよ？}}。
- 她在商店街抽中[[x:湯国市|湯國市]]旅行券，因為聽過旅館名而選了[[x:大地のゆりかご|大地搖籃]]{{src:1133 冰室拉比（心魔ver.）角色劇情 311333-3|商店街のくじ引きで湯国市への旅行券が当たってね}}。'''
details = details.rstrip() + '\n\n' + extra

# ---------------- info ----------------
info = [list(r) for r in core['info']]
for r in info:
    if r[0] == '學校／年齡':
        r[1] = R(r[1], '（服裝劇情中為 20 歲成人式拍預拍照）', '（服裝劇情裡即將滿 20 歲，為成人式拍了預拍照）')

secs = [
    {'id': 'overview', 't': '概要', 'md': overview},
    {'id': 'wish', 't': '願望與契約', 'md': wish},
    {'id': 'magic', 't': '固有魔法', 'md': magic},
    {'id': 'battle', 't': '戰鬥與魔女化身', 'md': battle},
    {'id': 'story', 't': '經歷', 'md': story_md},
    {'id': 'person', 't': '性格與喜好', 'md': psec['person']['md']},
    {'id': 'details', 't': '設定細節', 'md': details},
    {'id': 'power', 't': '戰力評估', 'md': R(csec['power']['md'], '| 手下留情仍輕勝 |', '| 交手輕勝，但小丘比趁機逃走，她承認是幸佳贏了 |')},
    {'id': 'potential', 't': '未現的可能', 'md': csec['potential']['md']},
    {'id': 'notes', 't': '考據筆記', 'md': notes},
]
page = {'id': 'c1002', 'tag': core['tag'], 'alias': core['alias'], 'info': info, 'secs': secs,
        'rel': relp['rel'], 'relAfter': 'person'}

# ---------------- first-mention links ----------------
sys.path.insert(0, M)
import linkfix
for s in page['secs']:
    if s['id'] != 'overview':
        s['md'], _ = linkfix.fix(s['md'])

# ---------------- src normalisation ----------------
s2s = json.load(open('/home/user/work/agg/scene2story.json'))
st = json.load(open('/home/user/work/content/stories.json'))
id2t = {it['id']: it['t'] for g in st['groups'] for it in g['items']}
NUM = {'一': 1, '二': 2, '三': 3, '四': 4, '五': 5, '六': 6, '七': 7, '八': 8, '九': 9, '十': 10, '十一': 11, '十二': 12}
ROM = {'一': 'I', '二': 'II'}
def ms_name(t):
    t = t.replace('Puella Historia 篇', 'Puella Historia篇')
    if t.startswith('Puella Historia篇・終章'): return 'Puella Historia篇・終章'
    m = re.match(r'^(Another Story )?第(一|二)部 (序章|第(.+)章)$', t)
    if m:
        pre = 'Another Story ' if m.group(1) else ''
        part = '第' + ROM[m.group(2)] + '部'
        ch = '序章' if m.group(3) == '序章' else '第%d章' % NUM[m.group(4)]
        return pre + part + ch
    return t
OVR = {'ev5102': '傳說的終章，光輝的盡頭', 'ev5108': '玩轉全神祭！', 'ev5172': '握成拳頭然後張開座談會',
       'ev5179': 'Winter Recollection～舊時物語', 'ev5180': 'Winter Recollection～夢幻物語',
       'ev5198': 'Puella Historia Pillar of Tomorrow', 'ev5199': 'Paradise Shift～歸還的物語～',
       'mr420221': '記憶博物館-和泉十七夜', 'mr4201310': '記憶博物館-序'}
RX = re.compile(r'\{\{src:([^}|]*)(\|[^}]*)?\}\}')
BODY = re.compile(r'^(\S+)\s+(.*?)\s+(\d{6}(?:-\d+)?(?:\s+\d{6}(?:-\d+)?)*)$')
def all_texts(p):
    for s in p['secs']: yield s['md']
    for r in p['rel']: yield r['md']
    for r in p['info']: yield r[1]
var = collections.defaultdict(collections.Counter)
def sid_of(body):
    for x in re.findall(r'(?<!\d)(\d{6})(?!\d)', body):
        if x in s2s: return s2s[x]
for t in all_texts(page):
    for m in RX.finditer(t):
        b = m.group(1).strip(); mm = BODY.match(b); sid = sid_of(b)
        if mm and sid: var[sid][mm.group(2)] += 1
canon = {}
for sid, c in var.items():
    if sid in OVR: canon[sid] = OVR[sid]
    elif sid.startswith('ms'): canon[sid] = ms_name(id2t[sid])
    elif sid.startswith(('cs', 'co')):
        base = collections.Counter()
        for v, n in c.items():
            base[re.sub(r'・?(角色劇情|服裝劇情)$', '', v)] += n
        canon[sid] = base.most_common(1)[0][0] + ('角色劇情' if sid.startswith('cs') else '服裝劇情')
    elif sid.startswith('lg'): canon[sid] = max(c, key=len)
    else: canon[sid] = c.most_common(1)[0][0]
changed = 0
def fix(t):
    global changed
    def sub(m):
        global changed
        b = m.group(1).strip(); mm = BODY.match(b); sid = sid_of(b)
        if not (mm and sid): return m.group(0)
        nb = f'{mm.group(1)} {canon[sid]} {mm.group(3)}'
        if nb != b: changed += 1
        return '{{src:' + nb + (m.group(2) or '') + '}}'
    return RX.sub(sub, t)
for s in page['secs']: s['md'] = fix(s['md'])
for r in page['rel']: r['md'] = fix(r['md'])
for r in page['info']: r[1] = fix(r[1])
print('src normalised', changed)
json.dump(canon, open(M + 'canon.json', 'w'), ensure_ascii=False, indent=0)

out = '/home/user/work/content/pages/c1002.json'
json.dump(page, open(out, 'w'), ensure_ascii=False, indent=1)
json.load(open(out))
print('written', sum(len(s['md']) for s in secs))
