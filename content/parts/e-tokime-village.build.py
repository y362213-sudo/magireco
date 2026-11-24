import json
P='/home/user/work/content/parts/e-tokime-village.'
secs=[('overview','概要'),('location','位置與環境'),('places','集落裡的地點'),('history','歷史'),('events','劇中發生的事'),('after','神子柴之後的自立'),('details','設定細節'),('notes','考據筆記')]
page={"id":"e-tokime-village",
"tag":"霧峰村深山裡的時女一族本家集落，曾被神子柴與惡鬼的結界藏起，如今靠觀光自立。",
"alias":"別名：時女的集落、本家集落",
"info":[["日文","時女集落"],["類別","地點（山村）"],["位置","[[e-kirimine-village|霧峰村]]的深山"],
 ["居住者","[[e-tokime-clan|時女一族]]本家、[[e-tokime-village-residents|時女集落的居民]]"],
 ["過去的支配者","[[e-kamikoshiba|神子柴]]（神官）"],
 ["出身者","[[c1025]]、[[c1027]]；[[c1026]]（後來移居）"],
 ["名產","[[e-daidaikko|橙橙子]]、香魚、溫泉"],
 ["相關儀式","[[e-mogi-no-gi|裳著之儀]]、[[e-shoko-no-gi|曙光之儀]]"],
 ["初登場","第二部第一章 {{src:1022-12 第II部第1章 102202-7}}"]],
"secs":[{"id":i,"t":t,"md":open(P+i+'.md').read().strip()} for i,t in secs],
"rel":[
 {"to":"e-tokime-clan","ty":"本家所在地","md":"時女一族的故鄉與本家，也是分家少女們的聯絡中心。"},
 {"to":"c1025","ty":"故鄉","md":"靜香在這裡出生長大，神子柴死後帶頭推動集落的觀光與自立。"},
 {"to":"c1026","ty":"移居","md":"跟著母親第一次來到集落，才知道自己是一族的後裔，在這裡成為巫。"},
 {"to":"c1027","ty":"故鄉","md":"沙緒家在比集落更靠山下的村子；神子柴支配時她被塑造成暗殺者。"},
 {"to":"e-kamikoshiba","ty":"過去的支配者","md":"以神官身分掌控集落，靠販賣巫的願望維持全村生計，並借惡鬼之力把集落藏起來。"},
 {"to":"e-witch-shuraku-akki","ty":"結界","md":"整個集落被這隻惡鬼的結界包覆，衛星照片也拍不到。"},
 {"to":"e-chiharu-mother","ty":"推動者","md":"神子柴死後集落重建的中心人物，把空屋改成資料館，替集落參加物產展。"},
 {"to":"e-shizuka-mother","ty":"居民","md":"住在集落，迎接回鄉的女兒們與客人。"},
 {"to":"e-satomi-tasuke","ty":"來訪者","md":"約四年前來調查集落文化並聽到巫的事；約兩年前再訪被集落之長趕回。"},
 {"to":"e-kirimine-village","ty":"所在地","md":"集落位於霧峰村的深山，從村子走山路才到。"}]}
json.dump(page,open('/home/user/work/content/pages/e-tokime-village.json','w'),ensure_ascii=False,indent=1)
