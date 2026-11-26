export const meta = {
  name: 'magireco-verify-tl3',
  description: 'One agent at a time: third-round fact-check of timeline event ranges not yet checked',
  phases: [ { title: 'Verify', detail: 'one range of about 60 events per agent' } ],
}
const EFFORT = 'high'
const W = '/home/user/work'
const GATE = `第一步（一定要先做）：用 Bash 執行 test -f /home/user/work/STOP_QUEUE && echo STOP。如果印出 STOP，什麼都不要讀、不要寫，只回一行 STOPPED。沒有印出就照下面的任務做。\n\n`
const V = (it) => {
  const path = `${W}/content/timeline/${it.id}.json`
  const rec = `${W}/verify/tl-${it.id}-r3-${it.a}.md`
  return GATE + `背景：「魔紀考據錄」是公開給大眾的魔法紀錄（マギアレコード）劇情考據百科。你是查核者，負責時間線 ${path} 的事件第 ${it.a} 到第 ${it.b - 1} 條（JSON 的 ev 陣列索引，從 0 起算；每條事件 w 時間、md 內文、src 出處、who 人物、k 排序鍵）。
先讀 ${W}/STYLE.md 的「考據紀律」與「標記語法」兩節（其他節不用讀）。開始前先看 ${rec} 是否已存在：已存在就只回一行 OK ${it.id}:${it.a} skipped。
之前查過的事件列在 ${W}/verify/tl-${it.id}.md（每行的 [數字] 是索引），那些不要再查。
做法：
1. 用 python 只讀出索引 ${it.a}–${it.b - 1} 的事件。挑其中 20–25 條之前沒查過、最關鍵或最容易出錯的：事件內容、時間位置（w 與 k 的先後）、人物、因果、死亡與存活、出處。
2. 每條到原始劇本 /home/user/corpus_dd/ 用 Grep 查證（日文；記得 head_limit；出處標記裡的 6 位數是場景編號，可用來定位）。查不到的換關鍵字再查一次。
3. 判定：正確／有誤／過度推論（文本沒說卻寫成事實）／出處不符（內容對但標的場景不對）。
4. 有問題的直接改：用 python 讀出整個 JSON、只改那幾條事件的欄位、立刻寫回（json.dump ensure_ascii=False, indent=1），讀寫之間不要停太久；k 只有在時間位置明顯錯時才改。保持原本的文風與格式。
5. 改完跑 python3 /home/user/tools/tl_check.py ${path}，修到沒有問題（日文引文裡的字不算簡體字）。
6. 寫查核紀錄 ${rec}：每條一行「判定｜[索引] 敘述摘要｜依據（單元 場景）｜修改內容」。
不要在回覆、指令或檔案裡大段抄錄劇本原文，引文 10–40 字。
Bash 一律前景執行：不要用 run_in_background，不要用 TaskStop（它需要使用者批准，會讓整條佇列卡住）；Grep 太慢就縮小路徑或加 head_limit。
最後只回一行：OK ${it.id}:${it.a} checked=<條數> fixed=<修改條數>`
}
const items = args.items || []
const res = []
for (const it of items) {
  const r = await agent(V(it), { label: `tl3:${it.id}:${it.a}`, phase: 'Verify', effort: EFFORT })
  res.push(r)
  if (String(r || '').startsWith('STOPPED')) { log('STOP_QUEUE found'); break }
}
return items.slice(0, res.length).map((it, i) => `${it.id}:${it.a}: ${res[i] ? String(res[i]).slice(0, 160) : 'FAILED'}`)
