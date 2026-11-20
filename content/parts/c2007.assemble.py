import json, re
P='/home/user/work/content/parts/'
core=json.load(open(P+'c2007.core.json'))
st=json.load(open(P+'c2007.story1.json'))
life=json.load(open(P+'c2007.life.json'))
rd=lambda f: open(P+f).read().strip()
cs={s['id']:s for s in core['secs']}
ls={s['id']:s for s in life['secs']}
def rep(t,a,b):
    assert a in t, a[:40]
    return t.replace(a,b)
def cut_sec(t, head):
    # remove a '### head' block up to the next '### ' or end
    i=t.index('### '+head)
    j=t.find('\n### ', i+4)
    return (t[:i].rstrip()+'\n\n'+t[j+1:]).strip() if j!=-1 else t[:i].rstrip()

# overview
ov=rd('c2007.edit.overview.md')

# wish: shrink Scene0 subsection
wish=cs['wish']['md']
i=wish.index('### Scene0 的渚')
wish=wish[:i]+('### Scene0 的渚\nScene0 的渚是魔女的「留戀的擬人化」，沒有簽約這回事，經過見「經歷」一節。眾人猜她的留戀是「世界第一的起司蛋糕」；[[c2009]]問她想做什麼時，她卻說沒有特別的願望，只要能這樣普通地過日子就好。'
  '{{src:Scene0 主線 Film 4 905116-040|このまま、フツーに過ごせれば他に望みなんて、ないのです}}')

magic=cs['magic']['md']
battle=cs['battle']['md']
battle=rep(battle,'她也曾和焰一邊吵架一邊合作，輕鬆打倒魔女，眩看了覺得兩人其實很合拍。{{src:Scene0 主線 Film 4 905117-030|いや、アレはアレで息が合っているのでは…？}}',
           '她也曾和焰一邊吵架一邊合作，輕鬆打倒魔女。')

# story
s=st['md']
i=s.index('### 成為魔法少女之前')
j=s.index('### 圓環之理之中')
s=s[:i]+rd('c2007.edit.story.before.md')+'\n\n'+s[j:]
s=rep(s,'之後一個很像夕的聲音請她殺了夕。','之後一個不知來歷的聲音一再請她殺了夕（這個聲音的考據見「考據筆記」）。')
a=s.index('強行消除屍山讓她的污穢急速增加。'); b=s.index('同一夜，夕擊昏了她。')
s=s[:a]+('強行消除屍山讓她的污穢急速增加。她放出[[x:ドッペル|魔女化身]]來排掉污穢，魔女化身卻失控暴走，差點吃掉黑江，經過見「戰鬥與魔女化身」一節。{{src:5215 Last Bird\'s Hope 521510-6}}'
  '她說自己狀態不穩時，魔女就會出現，某種程度上是她把魔女吸引過來的，不打倒就會越來越多。{{src:5215 Last Bird\'s Hope 521510-6|なぎさが呼び寄せているというか…}}')+s[b:]
s=rep(s,'她說第一次得到這股力量時也嚇了一大跳，看來是在〈Summer Pop Festival！〉之後的事。','她說第一次得到這股力量時也嚇了一大跳；這股力量很可能就是在〈Summer Pop Festival！〉裡得到的（見「考據筆記」）。')
s=rep(s,'把她救了出來被麻美抱住','把她救了出來。被麻美抱住')
s=rep(s,'活動〈Summer Pop Festival！～渚的炎炎暑假～〉\n這是','活動〈Summer Pop Festival！～渚的炎炎暑假～〉\n這是')

# notes
n=cs['notes']['md']
n=cut_sec(n,'Scene0 的渚是另一個人')
i=n.index('### 母親的結局與願望的落空'); j=n.index('\n### ',i+4)
n=n[:i]+rd('c2007.edit.notes.kei.md')+'\n'+n[j:]
n=n.strip()+'\n\n'+ls['notes']['md'].strip()

det=ls['details']['md']
det=rep(det,'她用狗尾草引開一群子貓','她用逗貓棒引開一群小貓')
det=rep(det,'最後和子貓一起睡著','最後和小貓一起睡著')
det=rep(det,'- **子貓**','- **小貓**')

secs=[('overview','概要',ov),('wish','願望與契約',wish),('magic','固有魔法',magic),('battle','戰鬥與魔女化身',battle),
('story','經歷',s),('person','性格與喜好',ls['person']['md']),('details','設定細節',det),('power','戰力評估',cs['power']['md']),
('potential','未現的可能',cs['potential']['md']),('notes','考據筆記',n)]
rel=list(life['rel'])
have={r['to'] for r in rel}
extra=[
 {"to":"c1030","ty":"受她鼓舞的人","md":"育夢沒有親身參與〈Summer Pop Festival！〉，是在[[c1028]]的服裝劇情裡聽姬奈說起渚，感嘆光看渚吃點心，周圍的人就會變得積極。姬奈原本也想請渚當育夢與[[c1029]]的榜樣。{{src:1028 藍家姬奈服裝劇情 710281-1|でも、百江さん…だっけ本当にすごいね}}"},
 {"to":"c3005","ty":"共同作戰","md":"〈神濱奶酪恐慌！〉的起司派對作戰中，七香也加入戰局，和眾人一起掃蕩被引來的元渚的魔女。{{src:5041 神濱奶酪恐慌！ 504101-9}}"},
 {"to":"c3057","ty":"賞月派對上的一問","md":"登入劇情〈睡眼朦朧的睡衣賞月派對〉裡，渚被送回三日月莊後問燈是不是[[c3048]]的姊姊。{{src:6251 睡眼朦朧的睡衣賞月派對 625101-8|あかりは蛍のお姉さんなのですか？}}"},
]
for e in extra:
    if e['to'] not in have: rel.append(e)
page={"id":"c2007","tag":core['tag'],"alias":core['alias'],"info":core['info'],
 "secs":[{"id":a,"t":b,"md":c.strip()} for a,b,c in secs],"rel":rel,"relAfter":"person"}
json.dump(page,open('/home/user/work/content/pages/c2007.json','w'),ensure_ascii=False,indent=1)
print('chars',sum(len(x['md']) for x in page['secs'])+sum(len(r['md']) for r in rel),'secs',len(page['secs']),'rel',len(rel))
