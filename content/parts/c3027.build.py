import json
P='/home/user/work/content/parts/c3027.'
def rd(n): return open(P+n+'.md',encoding='utf-8').read().strip()
story='\n\n'.join(rd(x) for x in ['5a.story','5b.story','5c.story','5d.story'])
secs=[
 {"id":"overview","t":"概要","md":rd('1.overview')},
 {"id":"wish","t":"願望與契約","md":rd('2.wish')},
 {"id":"magic","t":"固有魔法","md":rd('3.magic')},
 {"id":"battle","t":"戰鬥與魔女化身","md":rd('4.battle')},
 {"id":"story","t":"經歷","md":story},
 {"id":"person","t":"性格與喜好","md":rd('6.person')},
 {"id":"details","t":"設定細節","md":rd('7.details')},
 {"id":"power","t":"戰力評估","md":rd('8.power')},
 {"id":"potential","t":"未現的可能","md":rd('9.potential')},
 {"id":"notes","t":"考據筆記","md":rd('10.notes')},
]
info=[
 ["日文名","遊佐 葉月"],
 ["所屬","與[[c3026]]、[[c3028]]組成三人組，第二部起以中立保鑣[[e-tsutsuji-sisters|杜鵑姊妹]]身分活動；不加入[[e-kamihama-magia-union|神濱Magia聯盟]]"],
 ["居住／出身","兒童養護設施[[e-tsutsuji-house|杜鵑之家]]出身；簽約後一度住在外地，主線前回到[[e-kamihama|神濱市]]與兩人同住"],
 ["家人","親生父母死於車禍；與木葉、菖蒲是沒有血緣的姊妹"],
 ["學校／年齡","在學（校名未提）；菖蒲說約十七歲，木葉一次形容她是「普通的中學生」，年級不明"],
 ["願望","從與杜鵑之家有關的人身上消除三人的記錄（依刪去法推定）"],
 ["固有魔法","身體的掃描，能讀出對象的身體構造"],
 ["武器／戰鬥","武器外形未描寫；三人連攜中負責承接與定節奏，並擅長情報蒐集與交涉"],
 ["魔女化身","〈始於反覆的夢〉與兩人同時發動一次，名稱與外觀未描寫"],
 ["專長","料理（三人的料理擔當）、情報蒐集、交涉"],
 ["弱點","怕蟲、怕不穩的高處；習慣用笑臉掩飾情緒、獨自承擔"],
 ["將來的夢想","改革孤兒的處境，當政治家或在背後支持改變制度的人"],
 ["初登場","主線第一部第八章"],
]
rel=json.load(open(P+'rel.json',encoding='utf-8'))
page={"id":"c3027","tag":"杜鵑之家三人組的對外窗口，用笑臉和話術替一家人在神濱鋪路的現實主義者",
 "alias":"別名：葉月、杜鵑姊妹的一員",
 "info":info,"secs":secs,"rel":rel,"relAfter":"person"}
out='/home/user/work/content/pages/c3027.json'
json.dump(page,open(out,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
tot=sum(len(s['md']) for s in secs)+sum(len(r['md']) for r in rel)+len(page['tag'])+sum(len(i[1]) for i in info)
print('chars',tot,'secs',len(secs),'rel',len(rel))
