import json
P='/home/user/work/content/parts/e-banbanzai.'
def r(n): return open(P+n+'.md',encoding='utf-8').read().strip()
page={
 "id":"e-banbanzai",
 "tag":"由比鶴乃家經營的參京區中華料理店，口號是「味道50分，元氣滿分」",
 "alias":"別名：中華飯店萬萬歲、鶴乃家的店",
 "info":[
  ["日文","「中華飯店万々歳（ばんばんざい）」"],
  ["類別","地點（中華料理店）"],
  ["位置","[[e-sankyo-ward|參京區]]、[[e-suitoku-shopping-street|水德商店街]]"],
  ["經營者","[[e-tsuruno-father|鶴乃的父親]]（掌廚）、[[c1003]]（幫忙）"],
  ["創立","鶴乃的曾祖父；祖父時代發揚為神濱第一（鶴乃自述）"],
  ["店員","[[c1005]]（以幫忙名義打工）"],
  ["相關人物","[[c1001]]、[[c1002]]、[[c1004]]、[[c1009]]、[[c1014]]、[[c1040]]、[[c3024]]"],
  ["口號","「味は50点、元気は満点！」"],
  ["初登場","第一部第三章 {{src:1013-03 第I部第3章 101307-10}}"]
 ],
 "secs":[
  {"id":"overview","t":"概要","md":r('overview')},
  {"id":"location","t":"位置與環境","md":r('location')},
  {"id":"history","t":"由比家三代的店","md":r('history')},
  {"id":"main-story","t":"主線中發生的事","md":r('main')},
  {"id":"menu","t":"菜單與評價","md":r('menu')},
  {"id":"other-stories","t":"活動與其他劇情","md":r('events')},
  {"id":"details","t":"設定細節","md":r('details')},
  {"id":"notes","t":"考據筆記","md":r('notes')},
 ],
 "rel":[
  {"to":"c1003","ty":"老家","md":"由比家的店，也是鶴乃想守護、想重振的家業。她第一部拒絕瑪吉斯時，第一個舉出的就是萬萬歲。"},
  {"to":"e-tsuruno-father","ty":"店主","md":"現任掌廚。接手後料理評價下滑，店裡常常沒客人。"},
  {"to":"c1005","ty":"打工","md":"第一部被鶴乃找來以幫忙名義打工，附時薪與員工餐；曾一度辭去，後又回到店裡，自稱看板娘。"},
  {"to":"c1001","ty":"常客","md":"為了等柊音夢天天上門，吃遍店裡的拉麵；給五目拉麵打了50分。"},
  {"to":"c1002","ty":"常客","md":"一貫給50分，嘴上挑剔卻常來，也會說要在萬萬歲請客答謝別人。"},
  {"to":"c1014","ty":"常客","md":"約每月光顧一次的常客，這條線索讓彩羽一路找到柊家。"},
  {"to":"c1040","ty":"常客","md":"因為店裡人少而常來，坦白說出口後害鶴乃的父親落淚。"},
  {"to":"c1009","ty":"熟客","md":"享有友情折扣，評語是不算超好吃也不難吃，又嫌店裡擠、油、吵。"},
  {"to":"c3024","ty":"評論者","md":"部落格連載第100篇的主角，給了3顆星。"},
  {"to":"e-sankyo-ward","ty":"所在地","md":"店位於參京區，若菜紡稱它為參京區的町中華。"},
  {"to":"e-suitoku-shopping-street","ty":"所在地","md":"店在水德商店街，第一部胚胎夏娃逼近時險些受波及。"},
  {"to":"e-banbanzai-okamochi-box","ty":"相關道具","md":"活動〈Angels on the Road〉裡鶴乃使用的萬萬歲外送箱。"},
  {"to":"e-walnuts","ty":"競爭對手","md":"泳裝劇情裡在海邊擺攤對決，客人全排到Walnuts那邊。"}
 ]
}
json.dump(page,open('/home/user/work/content/pages/e-banbanzai.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
