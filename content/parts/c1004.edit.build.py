import json, re
P='/home/user/work/content/parts/'
core=json.load(open(P+'c1004.core.json')); s1=json.load(open(P+'c1004.story1.json'))['md']; s2=json.load(open(P+'c1004.story2.json'))['md']
life=json.load(open(P+'c1004.life.json'))
rd=lambda f: open(P+f).read().strip()
def split(md):
    out={}; order=[]; pre=''
    parts=re.split(r'(?m)^### ', md)
    pre=parts[0].strip()
    for x in parts[1:]:
        h,_,b=x.partition('\n'); out[h.strip()]=b.strip(); order.append(h.strip())
    return pre,out,order
_,A,oa=split(s1); pre2,B,ob=split(s2)
def rep(t,old,new,cnt=1):
    assert t.count(old)==cnt, (old[:40], t.count(old)); return t.replace(old,new)
# ---- story1: unify アイ naming
def ai(t):
    t=t.replace('她替它取名「愛（アイちゃん）」','她替它取名アイ（アイちゃん）')
    t=t.replace('從莎奈身上學會了善意的愛，最後選擇放手','アイ從莎奈身上學會了溫柔，最後選擇放手')
    # replace 愛 outside {{src}} not part of 愛香/疼愛/深愛/可愛
    segs=re.split(r'(\{\{src:[^}]*\}\})',t)
    segs=[s if s.startswith('{{src:') else re.sub(r'(?<![疼深可])愛(?!香)','アイ',s) for s in segs]
    return ''.join(segs)
for k in A: A[k]=ai(A[k])
# ch5 trims
k5='第一部 第五章：孤獨的盡頭'; t=A[k5]
t=rep(t,'大約十四天前，她向アイ坦白了更深的心事。她發現自己真正的願望其實是希望有人承認二葉莎奈可以存在，希望有一個可以待著的地方，可是她已經許願消失，這個願望再也不會實現了。アイ問，如果有需要妳的人來找妳呢？她回答，如果有人需要她、一路找到這裡，她也許會第一次信任那個人。',
 '大約十四天前，她向アイ坦白，自己真正想要的是有人承認她可以存在（詳見「願望與契約」），並說如果有人需要她、一路找到這裡，她也許會第一次信任那個人。')
t=rep(t,'離家大約一個月後，她回二葉家做「最後的整理」。家人全都在客廳，一切如常，沒有人注意到她。他們以為她還關在房間裡，每天照樣把晚餐送到她房門口。她留下一張字條，謝謝他們一直替她做飯，說以後不需要了，最後寫上「再見，二葉家的大家」。',
 '離家大約一個月後，她回二葉家做「最後的整理」，沒有一個家人察覺她站在客廳裡。她留下一張字條，向二葉家道別（經過見「願望與契約」）。')
A[k5]=t
k6='第一部 第六章：杯墊與記憶博物館'
A[k6]=rep(A[k6],'燈花又暗示，若能從魔法少女的咒縛中解放，或許連願望也能一併解除，莎奈忍不住問自己能不能不再當透明人。','燈花又暗示解放或許能連帶解除願望，讓她忍不住追問自己能不能不再當透明人。')
kd='第一部期間的日常'
A[kd]=rep(A[kd],'故事最後，她在心裡感謝彩羽在孤獨的深淵握住她的手，說現在覺得還好沒有一直一個人。{{src:1004 二葉莎奈角色劇情 310043-4|今は思うんです…ずっとひとりじゃなくてよかったって…}}','故事最後，她在心裡感謝彩羽在孤獨的深淵握住她的手（見「願望與契約」）。')
A[kd]=rep(A[kd],'住進三日月莊後的日子，散見於多位角色的角色劇情。','住進三日月莊後的日常，也散見於多位角色的角色劇情。')
k10='第二部 第十章：潛入光塚公民館'
A[k10]=rep(A[k10],'八千代也說明了她能力的限制，她能消除存在感，但要一直消除氣息消耗太大。{{src:1031-21 第II部第10章 集結の百禍編（第1/2段） 103101-11|常に気配を消し続けるには消耗が激しすぎるから}}只要和她保持身體接觸，她也能替對方消除魔力的氣息，所以潛入時她讓靜香握著她的手。',
 '潛入時她讓靜香握著她的手，藉身體接觸替對方一併消去魔力氣息；這次潛入也讓她能力的各種限制一一浮現（見「固有魔法」）。{{src:1031-21 第II部第10章 集結の百禍編（第1/2段） 103101-11|常に気配を消し続けるには消耗が激しすぎるから}}')
A[k10]=rep(A[k10],'她也注意到，在這裡無法放出魔女化身，持續淨化也有極限，所以想把消耗壓到最低，這暗示據點位在自動淨化系統範圍之外。','她注意到在這裡放不出魔女化身，這暗示據點位在自動淨化系統範圍之外。')
kh='三日月莊的日常'
A[kh]=rep(A[kh],'- **晴著**：在她自己的服裝劇情裡，新年時八千代送她和菲莉希亞晴著，莎奈腳被草履磨痛也忍著不說。八千代看出來後說「我們就像家人一樣，想什麼可以多說出口」，莎奈這才說出想繼續穿晴著。',
 '- **晴著**：在她自己的服裝劇情裡，新年時八千代送她和菲莉希亞晴著，莎奈腳被草履磨痛也忍著不說，被八千代點破後才說出想繼續穿（見「性格與喜好」）。')
# ---- story2 fixes
kb='〈Bittersweet AI Memory〉：與アイ重逢'
B[kb]=rep(B[kb],'借アイ的力量親手打倒了它 {{src:5125 Bittersweet AI Memory 512520-10|まだ話す時間、あるかな…？}}','借アイ的力量親手攻擊，最後一擊交給アイ完成 {{src:5125 Bittersweet AI Memory 512520-10|アイちゃん、お願い…！}}')
ki='第一部期間的插曲'
# PH 戰神子: drop first para (replaced by edit file), add closing
kp='Puella Historia 神濱戰神子篇：兩隻鵲'
paras=B[kp].split('\n\n'); assert paras[0].startswith('[[x:Puella Historia|')
ph_body='\n\n'.join(paras[1:])
ph_body=rep(ph_body,'鶴乃請露別在日記裡寫她們，露說會把她們寫成牽起銀河的鵲。','鶴乃請露別在日記裡寫她們，露說會把她們寫成牽起銀河的鵲。兩人隨後平安回到現代。')
ka='第二部結局之後：沒有彩羽和憂的日子'
pa=B[ka].split('\n\n'); assert pa[0].startswith('第二部的結局裡'); after2_tail='\n\n'.join(pa[1:])
# check story1 PH paragraph is consumed by edit files
assert 'PH終章 104101-7' in A['Puella Historia'] and '103401-1' in A['Puella Historia']
assert '315023-3' in A['第二部結局之後']
def sec(h,b): return f'### {h}\n\n{b}'
S=[]
S.append(rd('c1004.edit.s_before.md'))
S.append(sec('透明的日子',A['透明的日子']))
for h in [k5,k6,'第一部 第七章：從羽根之中回家']: S.append(sec(h,A[h]))
S.append(sec('第一部期間的插曲與日常', '活動劇情與登入劇情的時間大多只交代季節，和主線的先後要靠線索推定。本節以下各段按推定的劇中時間穿插排列，搞笑、夢境、IF 與聯動的性質會在各段註明。'+B[ki]+'\n\n'+A[kd]))
for h in ['第一部 第八章：萬年櫻','第一部 第九章：潛入菲恩特霍普','第一部 第十章：伊布與瓦爾普吉斯之夜']: S.append(sec(h,A[h]))
for h in ['〈三日月莊的Merry Christmas〉與〈在水名神社Happy New Year！〉','〈繽紛情人節〉：送給三日月莊的巧克力','第一部完結之後：聯盟、審判與調整屋之夜']: S.append(sec(h,B[h]))
S.append(sec('第一部之後：立志成為繪本作家',A['第一部之後：立志成為繪本作家']))
for h in ['〈三日月莊的Summer Vacation〉：卡姆貢之謎',kb,'三日月莊的四季：各篇活動的片段','〈詭計・騷亂・學園祭〉：在犯人眼中看見從前的自己']: S.append(sec(h,B[h]))
for h in ['第二部 序章至第一章：心魔現身','第二部 第二章至第三章：憂被擄','第二部 第四章：再會無名人工智慧','第二部 第五章至第六章：監獄與菲莉希亞的家','Another Story 第二部第六章：寫不出繪本的日子','第二部 第七章：二木決戰','第二部 第八章至第九章：繪本與靜香',k10,'第二部 第十一章至第十二章：鏡之魔女']: S.append(sec(h,A[h]))
for h in ['第二部時期的活動','登入劇情與鏡界裡的片段']: S.append(sec(h,B[h]))
S.append(rd('c1004.edit.s_after2.md')+'\n\n'+after2_tail)
S.append(rd('c1004.edit.s_ph1.md')+'\n\n'+ph_body)
S.append(rd('c1004.edit.s_ph2.md'))
for h in ['〈Paradise Shift〉：廣播劇與送別','最後的道別與之後']: S.append(sec(h,B[h]))
S.append(sec(kh,A[kh])); S.append(sec('其他時間軸與聯動中的莎奈',A['其他時間軸與聯動中的莎奈']))
used_a={'成為魔法少女之前','Puella Historia','第二部結局之後',kd,kh,'其他時間軸與聯動中的莎奈','透明的日子','第一部之後：立志成為繪本作家'}
story='\n\n'.join(S)
for h in oa:
    assert ('### '+h) in story or h in used_a, ('missing A',h)
for h in ob:
    assert ('### '+h) in story or h in (ki,kp,ka,'〈Pillar of Tomorrow〉：彩羽與憂歸來'), ('missing B',h)
story=pre2+'\n\n'+story if False else story
open(P+'c1004.edit.story.md','w').write(story)
# ---- core section fixes
cs={s['id']:s for s in core['secs']}
cs['wish']['md']=rep(cs['wish']['md'],'家裡待不下去，她放學後便在街上漫無目的地走。','家裡待不下去，門禁也沒人管，她放學後便在街上漫無目的地走。')
cs['magic']['md']=rep(cs['magic']['md'],'她在北養的領主水名正綱面前','她在露的父親、領主[[x:水名正綱|水名正綱]]面前')
cs['power']['md']=rep(cs['power']['md'],'是她單獨潛入敵陣，換上羽根的長袍偽裝，一路打倒押送的白羽根，救出無法變身的彩羽。','是她單獨潛入敵陣，打倒一名黑羽根、奪來長袍偽裝，向白羽根套出彩羽的下落，再擊破牢門救出彩羽。')
ls={s['id']:s for s in life['secs']}
notes=cs['notes']['md'].strip()+'\n\n'+ls['notes']['md'].strip()
# move 未解之處 to the end
m=re.search(r'(?s)### 未解之處\n.*?(?=\n### |\Z)',notes); un=m.group(0).strip(); notes=(notes[:m.start()]+notes[m.end():]).strip()+'\n\n'+un
secs=[{"id":"overview","t":"概要","md":rd('c1004.edit.overview.md')},
 cs['wish'],cs['magic'],cs['battle'],{"id":"story","t":"經歷","md":story},
 ls['person'],ls['details'],cs['power'],cs['potential'],{"id":"notes","t":"考據筆記","md":notes}]
rel=list(life['rel']); add=json.load(open(P+'c1004.edit.rel_add.json'))
ids=[r['to'] for r in rel]
def ins_after(after,item):
    i=[r['to'] for r in rel].index(after); rel.insert(i+1,item)
first={'e-kyubey':'e-sana-mother','c1045':'c1046','c1019':'c1018','c1010':'c1006'}
for a in add:
    assert a['to'] not in ids, a['to']
    if a['to'] in first and first[a['to']]: ins_after(first[a['to']],a)
    else: rel.append(a)
page={"id":"c1004","tag":core['tag'],"alias":core['alias'],"info":core['info'],"secs":secs,"rel":rel,"relAfter":"person"}
json.dump(page,open('/home/user/work/content/pages/c1004.json','w'),ensure_ascii=False,indent=1)
print('ok', len(story), len(rel))
