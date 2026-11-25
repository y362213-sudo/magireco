export const meta = {
  name: 'magireco-format',
  description: 'One agent at a time: unify the format of info rows and the innate magic table (no fact changes)',
  phases: [ { title: 'Format', detail: 'one batch of rows per agent' } ],
}
const EFFORT = 'high'
const W = '/home/user/work'
const GATE = `第一步（一定要先做）：用 Bash 執行 test -f /home/user/work/STOP_QUEUE && echo STOP。如果印出 STOP，什麼都不要讀、不要寫，只回一行 STOPPED。沒有印出就照下面的任務做。\n\n`
const F = (n) => GATE + `背景：「魔紀考據錄」是公開給大眾的魔法紀錄（マギアレコード）劇情考據百科。你負責格式統一的第 ${n} 批。
先讀 ${W}/FORMAT_SPEC.md（規則，照它做），再讀 ${W}/STYLE.md 的「標記語法」與「用字」兩節。
素材：${W}/fmt/batch_${n}.json（每筆 id、page＝所屬頁面、key＝欄位名、value＝目前內容；id 開頭是 magic 的是固有魔法表的列）。開始前先看 ${W}/fmt/out_${n}.json 是否已存在：已存在且檢查通過就只回一行 OK batch=${n} skipped。
做法：逐筆照規則改寫，只改寫法、不改事實。需要確認譯名時讀該頁 ${W}/content/pages/<page>.json 的正文；需要補出處時 Grep /home/user/corpus_dd/（記得 head_limit）。不需要改的不要列。
輸出 ${W}/fmt/out_${n}.json：{"<id>": "<新內容>", ...}，用 python json.dump(ensure_ascii=False, indent=1)。每處理約 40 筆就存檔一次（先讀已存的再合併）。
寫完跑 python3 /home/user/tools/fmt_check.py ${W}/fmt/out_${n}.json，修到 problems=0 且 lint 沒有問題（日文引文裡的字不算簡體字）。
不要在回覆、指令或檔案裡大段抄錄劇本原文，引文 10–40 字。
最後只回一行：OK batch=${n} changed=<改了幾筆> of=<本批筆數>`
const items = args.items || ['00', '01', '02']
const res = []
for (const n of items) {
  const r = await agent(F(n), { label: `fmt:${n}`, phase: 'Format', effort: EFFORT })
  res.push(r)
  if (String(r || '').startsWith('STOPPED')) { log('STOP_QUEUE found'); break }
}
return items.slice(0, res.length).map((n, i) => `${n}: ${res[i] ? String(res[i]).slice(0, 160) : 'FAILED'}`)
