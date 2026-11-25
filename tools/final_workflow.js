export const meta = {
  name: 'magireco-final-content',
  description: 'One agent at a time: innate magic table, glossary curation, home page',
  phases: [ { title: 'Final', detail: 'magic, glossary, home' } ],
}
const EFFORT = 'high'
const W = '/home/user/work'
const GATE = `第一步（一定要先做）：用 Bash 執行 test -f /home/user/work/STOP_QUEUE && echo STOP。如果印出 STOP，什麼都不要讀、不要寫，只回一行 STOPPED。沒有印出就照下面的任務做。\n\n`
const COMMON = GATE + `背景：「魔紀考據錄」是面向考據粉絲、公開給大眾的魔法紀錄（マギアレコード）劇情考據百科，文字像面向民眾的《時間簡史》。
動筆前必讀：${W}/STYLE.md（文風、考據紀律、標記語法、用字）。
連結：角色清單 ${W}/agg/char_registry.json（只連 page 為 true 的 id）；全部條目 ${W}/content/entities.json。連結寫 [[c1002]]、[[e-kyubey|丘比]] 或 [[x:日文名]]。
已寫好的內容：角色頁與條目頁 ${W}/content/pages/*.json，專題 ${W}/content/articles/*.json（網址 #a-<slug>），時間線 ${W}/content/timeline.json（網址 #timeline）。
查證：原始劇本 /home/user/corpus_dd/（日文，用 Grep，記得 head_limit）。不要在回覆、指令或檔案裡大段抄錄劇本原文。
寫完的 Markdown 用 python3 /home/user/tools/check_page.py <json> --part 自查（把文字包成 {"md": "..."} 或 {"secs":[{"id":..,"t":..,"md":..}]} 的暫存 JSON），修到沒有問題（日文引文裡的字不算簡體字）。`
const MAGIC = `${COMMON}

任務：固有魔法表 ${W}/content/magic.json。
素材：${W}/plan/magic_rows.json（174 位角色：id、name、w＝願望、m＝固有魔法、doppel＝魔女化身，都取自角色頁資訊欄）。w 或 m 空白的，讀該角色頁 JSON 的 wish、magic 小節補上（一句話，可含連結與出處標記）。也可參考專題 innate-magic-rules.json、wishes-and-contracts.json、magic-interactions.json。
1. 定分類 cats：8–12 類，例如治癒・修復、精神・記憶、時間・因果、空間・結界、強化・變化、操縱・召喚、感知・預知、創造・幻象、破壞・攻擊、契約・規則… 依實際分布調整。格式 [["heal","治癒・修復"], ...]（id 用英文小寫）。
2. 每位角色歸一類（最主要的那一類）。
3. 寫 intro（2–3 段：固有魔法是什麼、和願望的關係、這張表怎麼讀）與 outro（1–2 段：從分布看得出的規律，例如哪類最多、願望與魔法的對應有哪些例外；可連到專題〈願望與固有魔法的規律〉等）。
輸出 ${W}/content/magic.json：{"intro": md, "outro": md, "cats": [[id,名]], "rows": [{"id":"c1001","w":"願望（短句）","m":"固有魔法（短句）","cat":"heal"}]}。w、m 保留素材的內容（過長的可縮成一兩句，保留連結與出處標記）。用 python 讀素材、套上你的分類後 json.dump(ensure_ascii=False, indent=1)。
最後只回一行：OK magic rows=<n> cats=<n>`
const GLOSS = `${COMMON}

任務：辭典整理。網站的辭典會自動收錄所有非角色條目（${W}/content/entities.json 裡有頁面的設定條目），另外加上 ${W}/plan/glossary_terms.json 的術語（閱讀員從劇本記下的 2433 個詞：t 中文、j 日文、md 說明、n 被記錄次數；已排除和條目同名的）。
請整份讀完術語檔，判斷：
- drop：沒有考據價值的（普通名詞、一次性小道具、只是劇情描述的短語、說明錯誤又查不清的、和條目實際重複只是寫法不同的）。
- merge：同一個詞的不同譯法或寫法，留一個為主詞條，其餘併入。
- fix：說明有錯、譯名不一致（以條目與角色頁的譯名為準）、用字不合 STYLE 的，給出改好的說明（一句到三句）；需要時回原文查證。說明裡可以加連結。
- k：每個留下的詞給一個類別（term 一般用語、ability 能力、item 道具、place 地點、organization 組織、concept 概念、event 事件），預設 term，只列不是 term 的。
輸出 ${W}/plan/glossary_edits.json：{"drop":[t...], "merge":{"主詞":[被併的 t...]}, "fix":{"t":"新說明"}, "k":{"t":"ability"}, "intro":"辭典頁導言（1–2 段）"}。
工作量大，分批處理、每批存檔（${W}/plan/glossary_edits.<批號>.json），最後合併。不必改寫每一條，只列需要動的。
最後只回一行：OK glossary drop=<n> merge=<n> fix=<n>`
const HOME = `${COMMON}

任務：首頁 ${W}/content/home.json。先讀現有的檔案（保留 eyebrow、lede、introTitle、pathTitle、doors，不要改），補上：
1. intro：《時間簡史》式導讀，4–6 段。魔法紀錄的故事從哪裡開始、神濱為什麼特別、魔法少女的命運、第一部到第二部的主線脈絡、這部百科能帶讀者看到什麼。用連結把讀者帶到角色、條目、專題（專題提到時寫「詳見專題〈標題〉」）。
2. path：建議閱讀順序，8–12 項，格式 [["#a-start-here","標題","一句說明"], ["#c1001","環彩羽","…"], ["#timeline","時間線","…"]]。網址：角色與條目 #<id>，專題 #a-<slug>，其他頁面 #timeline、#magic、#power、#stories、#glossary、#chars、#world、#systems、#potential。
3. facts：50–70 條冷知識，每條一到兩句，附連結與出處標記 {{src:單元 場景6位|引文}}。從角色頁的 details 小節、條目頁、專題裡挑真正有趣、少有人知道的細節，涵蓋各陣營與各類條目，不要集中在主角群。每條都回原文確認出處。
用 python 讀現有檔案、填入後 json.dump(ensure_ascii=False, indent=1)。facts 每寫 15 條就存一份暫存 ${W}/content/parts/home.facts.<批號>.json。
最後只回一行：OK home intro=<字數> path=<n> facts=<n>`
const items = args.items || ['magic', 'glossary', 'home']
const P = { magic: MAGIC, glossary: GLOSS, home: HOME }
const res = []
for (const k of items) {
  const r = await agent(P[k], { label: `final:${k}`, phase: 'Final', effort: EFFORT })
  res.push(r)
  if (String(r || '').startsWith('STOPPED')) { log('STOP_QUEUE found'); break }
}
return items.slice(0, res.length).map((k, i) => `${k}: ${res[i] ? String(res[i]).slice(0, 200) : 'FAILED'}`)
