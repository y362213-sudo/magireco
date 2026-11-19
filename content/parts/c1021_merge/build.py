import json,re
P='/home/user/work/content/parts/'
core=json.load(open(P+'c1021.core.json')); life=json.load(open(P+'c1021.life.json'))
cs={s['id']:s for s in core['secs']}; ls={s['id']:s for s in life['secs']}
def rep(t,a,b):
    assert a in t,a[:40]; return t.replace(a,b)
def secsplit(md):
    out=[]
    for ch in re.split(r'(?m)^(?=### )',md):
        if ch.strip(): out.append(ch.strip())
    return out
# battle
b=cs['battle']['md']
i=b.index('代價隨之而來。'); j=b.index('\n',i)
b=b[:i]+'代價隨之而來。她得知[[c3021]]已經戰死，心中出現空隙，心魔趁虛奪走了她的身體，連聯盟、時女一族和 Promised Blood 聯手也壓不住（經過見〈經歷〉）。{{src:1028-18 第II部第7章 102804-12|彼女たちは、私が生かすべき魔法少女}} 丘比後來說她當時被四顆心魔之石支配。{{src:1029-19 第II部第8章 102909-6|紅晴結菜は４つのキモチの石で支配されているし}} 她的靈魂寶石開始發黑，直到彩羽讓心魔離開才得救。兩人醒來後，她只說了一句「還活著」。{{src:1028-18 第II部第7章 102804-22|…………生きてる}} 她日後回顧，自己一次承受四個心魔就已經超過極限。{{src:1032-22 第II部第11章 103204-6|私も４つで限界を超えた…}}'+b[j:]
b=rep(b,' 事後靈異網站報導 F 市出現了兩人一組的吸血鬼。這段劇情應是卡片〈結菜·樹里（吸血鬼ver.）〉造型的由來。',' 事後靈異網站報導 F 市出現了兩人一組的吸血鬼。這段劇情和卡片〈結菜·樹里（吸血鬼ver.）〉造型的關係，見〈考據筆記〉。')
# power
pw=cs['power']['md']
pw=rep(pw,'她還在第二部第八章當場擊殺了一隻現身說明的丘比。{{src:1029-19 第II部第8章 102909-6}}','第二部第八章，一隻現身說明的丘比在她應了一句「是啊」之後發出慘叫，劇本暗示是她當場出手擊殺。{{src:1029-19 第II部第8章 102909-6|キュゥべえ：ギュイッ！}}')
pw=rep(pw,'| 以對象變更從背後攻擊佔上風，被彩羽打斷 |','| 以對象變更從背後攻擊佔上風，被彩羽打斷（〈麗與祕密與送別會〉寫她一度被壓制） |')
# details
dt=ls['details']['md']
lines=dt.split('\n'); drop=['〈御魂的特訓 月出里篇〉裡','〈神濱大運動會〉（搞笑活動）裡','冰室拉比的白日夢裡，她帶','2022 年情人節，她和樹里買完','2023 年新年搶福袋','Another Story 第二部第三章結尾，她和朔夜一起看日出','服裝劇情裡她在神濱巧遇彩羽','地域貢獻活動包括撿垃圾','第二天的兒童會上，她選了','她說這次雖被樹里她們的奔放']
n0=len(lines)
lines=[l for l in lines if not any(l.startswith('- '+d) for d in drop)]
assert n0-len(lines)==len(drop),(n0,len(lines))
dt='\n'.join(lines)
dt=rep(dt,'**萬聖節與兒童會**','**萬聖節之後**')
dt=rep(dt,'服裝劇情記下了同一個家庭的另一天。市長','以下三則出自服裝劇情的家庭場景，劇本沒有標明時間，歸入這段生活屬於推測（見〈考據筆記〉）。在結菜的服裝劇情裡，市長')
# notes
cn=secsplit(cs['notes']['md']); ln=secsplit(ls['notes']['md'])
cd={s.split('\n',1)[0][4:]:s for s in cn}; ld={s.split('\n',1)[0][4:]:s for s in ln}
print(list(cd),list(ld))
k14=[k for k in cd if '十四年' in k][0]
cd[k14]=rep(cd[k14],'結菜與樹里藉心魔之石進入青的靈魂記憶，從嬰兒期開始扮演她的母親，','結菜、樹里與光藉心魔之石進入青的靈魂記憶，結菜與樹里從嬰兒期開始扮演她的母親、光扮演鄰家姊姊，')
ku=[k for k in cd if '未解' in k][0]
u=cd[ku]; i=u.index('- **劇本標籤錯亂**'); cd[ku]=u[:i].rstrip()
kl=[k for k in ld if '說話者' in k][0]
lab=ld[kl]
lab=rep(lab,'除了紅晴結菜角色劇情回想段落（310212-1）的標籤錯亂，以下幾處的說話者標記也與語境不符，引用時要小心。','以下幾處劇本的說話者標記與語境不符，引用時要小心。\n- 紅晴結菜角色劇情 310212-1 的回想段落裡，說話者標籤大量錯置，教師與不良學生的台詞被標成「先輩」或「結菜」，要依語氣判斷是誰在說話。{{src:1021 紅晴結菜角色劇情 310212-1}}\n- 伊並滿角色劇情的夢境段落裡，竜ケ崎成員的台詞也有被標成結菜的情形。{{src:3022 伊並滿角色劇情 330223-3}}')
juri=open('juri_note.md').read().strip()
order=[cd[k] for k in cd if '信條' in k]+[cd[k] for k in cd if '選戰' in k]+[juri,cd[k14]]+[ld[k] for k in ld if '服裝' in k]+[cd[k] for k in cd if '速度' in k]+[cd[k] for k in cd if '鬼與虎' in k]+[ld[k] for k in ld if '黃泉' in k]+[cd[k] for k in cd if '分歧' in k]+[ld[k] for k in ld if '吸血鬼' in k]+[cd[ku],lab]
assert len(order)==12,len(order)
notes='\n\n'.join(order)
secs=[
 {'id':'overview','t':'概要','md':open('overview.md').read().strip()},
 {'id':'wish','t':'願望與契約','md':cs['wish']['md']},
 {'id':'magic','t':'固有魔法','md':cs['magic']['md']},
 {'id':'battle','t':'戰鬥與魔女化身','md':b},
 {'id':'story','t':'經歷','md':open('story.md').read().strip()},
 {'id':'person','t':'性格與喜好','md':ls['person']['md']},
 {'id':'details','t':'設定細節','md':dt},
 {'id':'power','t':'戰力評估','md':pw},
 {'id':'potential','t':'未現的可能','md':cs['potential']['md']},
 {'id':'notes','t':'考據筆記','md':notes},
]
page={'id':'c1021','tag':core['tag'],'alias':core['alias'],'info':core['info'],'secs':secs,'rel':life['rel'],'relAfter':'person'}
json.dump(page,open('/home/user/work/content/pages/c1021.json','w'),ensure_ascii=False,indent=1)
print('ok')
p=json.load(open('/home/user/work/content/pages/c1021.json'))
for r in p['rel']:
    if r['to']=='c1023':
        r['md']=rep(r['md'],'為此結菜和樹里進入青的靈魂記憶','為此結菜和樹里帶著光進入青的靈魂記憶')
json.dump(p,open('/home/user/work/content/pages/c1021.json','w'),ensure_ascii=False,indent=1)
