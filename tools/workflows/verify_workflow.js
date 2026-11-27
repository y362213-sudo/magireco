export const meta = {
  name: 'magireco-verify',
  description: 'One agent at a time: fact-check key pages (articles, strongest, main characters) against the script and fix errors',
  phases: [ { title: 'Verify', detail: 'one page per agent' } ],
}
const EFFORT = 'high'
const W = '/home/user/work'
const GATE = `第一步（一定要先做）：用 Bash 執行 test -f /home/user/work/STOP_QUEUE && echo STOP。如果印出 STOP，什麼都不要讀、不要寫，只回一行 STOPPED。沒有印出就照下面的任務做。\n\n`
const V = (it) => {
  const path = it.kind === 'art' ? `${W}/content/articles/${it.id}.json` : it.kind === 'tl' ? `${W}/content/timeline/${it.id}.json` : `${W}/content/pages/${it.id}.json`
  const rid = it.kind === 'tl' ? `tl-${it.id}` : it.id
  const lint = it.kind === 'tl' ? `python3 /home/user/tools/tl_check.py ${path}` : `python3 /home/user/tools/check_page.py ${path}${it.kind === 'art' ? ' --part' : ''}`
  const tlnote = it.kind === 'tl' ? `\n這是時間線的一份（JSON 的 ev 陣列，每條事件 w 時間、md 內文、src 出處、who 人物、k 排序鍵）。挑 25 條事件查：事件內容、時間位置（w 與 k 的先後）、人物、出處。修改時只改有問題的事件欄位，k 只有在時間位置明顯錯時才改。` : ''
  return GATE + `背景：「魔紀考據錄」是公開給大眾的魔法紀錄（マギアレコード）劇情考據百科。你是查核者，負責一頁：${path}。${tlnote}
先讀 ${W}/STYLE.md 的「考據紀律」與「標記語法」兩節（其他節不用讀）。開始前先看 ${W}/verify/${rid}.md 是否已存在：已存在就只回一行 OK ${it.id} skipped。
做法：
1. 讀這一頁（大檔分段讀）。挑 15–25 條最關鍵、最容易出錯的敘述：誰做了什麼、時間先後、因果、死亡與存活、組織歸屬、能力的具體效果、數字、引文是否出自那個場景、推測有沒有標明是推測、譯名是否和角色清單 ${W}/agg/char_registry.json 及條目 ${W}/content/entities.json 一致。主角群與重大事件的敘述優先。
2. 每條到原始劇本 /home/user/corpus_dd/ 用 Grep 查證（日文；記得 head_limit；出處標記裡的 6 位數是場景編號，可用來定位）。查不到的換關鍵字再查一次。
3. 判定：正確／有誤／過度推論（文本沒說卻寫成事實）／出處不符（內容對但標的場景不對）。
4. 有誤、過度推論、出處不符的，直接改這一頁的 JSON：只改有問題的句子，保持原本的文風與格式；過度推論改成有依據的說法或明確標示為推測；出處改成正確的場景。用 python 讀寫 JSON（json.dump ensure_ascii=False, indent=1），不要整頁重寫。
5. 改完跑 ${lint}，修到沒有問題（日文引文裡的字不算簡體字）。
6. 寫查核紀錄 ${W}/verify/${rid}.md：每條一行「判定｜敘述摘要｜依據（單元 場景）｜修改內容」。
不要在回覆、指令或檔案裡大段抄錄劇本原文，引文 10–40 字。
Bash 一律前景執行：不要用 run_in_background，不要用 TaskStop（它需要使用者批准，會讓整條佇列卡住）；Grep 太慢就縮小路徑或加 head_limit。
最後只回一行：OK ${it.id} checked=<條數> fixed=<修改條數>`
}
const items = args.items || []
const res = []
for (const it of items) {
  const r = await agent(V(it), { label: `verify:${it.id}`, phase: 'Verify', effort: EFFORT })
  res.push(r)
  if (String(r || '').startsWith('STOPPED')) { log('STOP_QUEUE found'); break }
}
return items.slice(0, res.length).map((it, i) => `${it.id}: ${res[i] ? String(res[i]).slice(0, 160) : 'FAILED'}`)
