export const meta = {
  name: 'magireco-verify-char3',
  description: 'One agent at a time: supplementary fact-check of character pages, claims not checked before',
  phases: [ { title: 'Verify', detail: 'one character page per agent' } ],
}
const EFFORT = 'high'
const W = '/home/user/work'
const GATE = `第一步（一定要先做）：用 Bash 執行 test -f /home/user/work/STOP_QUEUE && echo STOP。如果印出 STOP，什麼都不要讀、不要寫，只回一行 STOPPED。沒有印出就照下面的任務做。\n\n`
const V = (it) => {
  const path = `${W}/content/pages/${it.id}.json`
  const rec = `${W}/verify/${it.id}-r3.md`
  return GATE + `背景：「魔紀考據錄」是公開給大眾的魔法紀錄（マギアレコード）劇情考據百科。你是查核者，負責角色頁 ${path} 的補查。
先讀 ${W}/STYLE.md 的「考據紀律」與「標記語法」兩節（其他節不用讀）。開始前先看 ${rec} 是否已存在：已存在就只回一行 OK ${it.id} skipped。
這頁之前已經查過一輪，紀錄在 ${W}/verify/${it.id}.md（裡面的敘述已查證，不要再查）。這次要查的是之前沒抽到的部分。
做法：
1. 讀這一頁（大檔分段讀）和之前的查核紀錄。找出之前沒查過、或查得很少的小節，從那些小節挑 20–25 條最關鍵、最容易出錯的敘述：誰做了什麼、時間先後、因果、死亡與存活、組織歸屬、能力的具體效果、數字、引文是否出自那個場景、推測有沒有標明是推測（角色的推測或說法不要寫成事實）、程度與時間有沒有誇大（例如「多年」「長年」「吐血」）、有沒有混進劇本以外的資料（卡面、設定集以外的遊戲外資料）。
2. 每條到原始劇本 /home/user/corpus_dd/ 用 Grep 查證（日文；記得 head_limit；出處標記裡的 6 位數是場景編號，可用來定位）。查不到的換關鍵字再查一次。
3. 判定：正確／有誤／過度推論（文本沒說卻寫成事實）／出處不符（內容對但標的場景不對）。
4. 有誤、過度推論、出處不符的，直接改這一頁的 JSON：只改有問題的句子，保持原本的文風與格式；過度推論改成有依據的說法或明確標示為推測；出處改成正確的場景。用 python 讀寫 JSON（json.dump ensure_ascii=False, indent=1），不要整頁重寫。
5. 改完跑 python3 /home/user/tools/check_page.py ${path}，修到沒有問題（日文引文裡的字不算簡體字）。
6. 寫查核紀錄 ${rec}：每條一行「判定｜敘述摘要（註明小節）｜依據（單元 場景）｜修改內容」。
不要在回覆、指令或檔案裡大段抄錄劇本原文，引文 10–40 字。
Bash 一律前景執行：不要用 run_in_background，不要用 TaskStop（它需要使用者批准，會讓整條佇列卡住）；Grep 太慢就縮小路徑或加 head_limit。
最後只回一行：OK ${it.id} checked=<條數> fixed=<修改條數>`
}
const items = args.items || []
const res = []
for (const it of items) {
  const r = await agent(V(it), { label: `char3:${it.id}`, phase: 'Verify', effort: EFFORT })
  res.push(r)
  if (String(r || '').startsWith('STOPPED')) { log('STOP_QUEUE found'); break }
}
return items.slice(0, res.length).map((it, i) => `${it.id}: ${res[i] ? String(res[i]).slice(0, 160) : 'FAILED'}`)
