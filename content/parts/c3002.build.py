import json,sys
sys.path.insert(0,'/home/user/work/content/parts')
P='/home/user/work/content/parts/c3002.'
exec(open(P+'rel.py').read())
secs=[('overview','概要','1.overview'),('wish','願望與契約','2.wish'),('magic','固有魔法','3.magic'),('battle','戰鬥與魔女化身','4.battle'),('story','經歷','5.story'),('person','性格與喜好','6.person'),('details','設定細節','7.details'),('power','戰力評估','8.power'),('potential','未現的可能','9.potential'),('notes','考據筆記','10.notes')]
page={
 "id":"c3002",
 "tag":"參京院的啦啦隊員兼棒球社經理，為了讓高燒的哥哥上場而簽約，用應援替同伴打氣的魔法少女",
 "alias":"別名：夏希、空穂さん（焰的稱呼）、空穂先輩（花凜的稱呼）、空穂君（十七夜的稱呼）、魔法少女チアリーダー（自稱）、大家的勝利女神（晶的說法）、神濱的可愛幽靈（萬聖節感大賽）",
 "info":[
  ["日文名","空穂 夏希"],
  ["所屬","[[x:神浜マギアユニオン|神濱Magia聯盟]]；[[x:神浜学生会議|神濱學生會議]]的參與者"],
  ["居住／出身","[[x:神浜市|神濱市]]；從小在[[x:水徳商店街|水德商店街]]買東西"],
  ["學校／年齡","[[x:参京院教育学園|參京院教育學園]]中等部二年級；啦啦隊部兼棒球社經理"],
  ["家人","哥哥（[[x:夏希の兄|空穗夏希的哥哥]]，當年隊伍的王牌）、父親。家人不知道魔法少女的事"],
  ["願望","讓縣大會決賽當天高燒倒下的哥哥站上球場，也就是治好哥哥的病"],
  ["固有魔法","劇中未明說。她的應援屢次讓同伴湧出力量，也曾在想保護同伴時臨場做出防禦魔法"],
  ["武器／戰鬥","武器劇中未描寫；擅長後方援護與應援，單打能力弱"],
  ["魔女化身","劇中未登場"],
  ["口頭禪","「ゴー・ファイ・ウィン！」「おっしゃー！」"],
  ["初登場","主線第一部第十章：對抗瓦爾普吉斯之夜時攬下聲援的工作"],
 ],
 "secs":[{"id":i,"t":t,"md":open(P+f+'.md').read().strip()} for i,t,f in secs],
 "rel":[{"to":a,"ty":b,"md":c} for a,b,c in REL],
 "relAfter":"person",
}
json.dump(page,open('/home/user/work/content/pages/c3002.json','w'),ensure_ascii=False,indent=1)
print('written')
