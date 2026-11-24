export const meta = {
  name: 'magireco-timeline',
  description: 'One agent at a time: timeline era writers (11 parts), STOP_QUEUE gate between items',
  phases: [ { title: 'Timeline', detail: 'one era part per agent' } ],
}
const EFFORT = 'high'
const W = '/home/user/work'
const P = `${W}/plan/timeline`
const O = `${W}/content/timeline`
const GATE = `第一步（一定要先做）：用 Bash 執行 test -f /home/user/work/STOP_QUEUE && echo STOP。如果印出 STOP，什麼都不要讀、不要寫，只回一行 STOPPED。沒有印出就照下面的任務做。\n\n`
const COMMON = GATE + `背景：「魔紀考據錄」是面向考據粉絲、公開給大眾的魔法紀錄（マギアレコード）劇情考據百科，文字像面向民眾的《時間簡史》。
動筆前必讀：${W}/STYLE.md（文風、考據紀律、標記語法、用字），以及 ${W}/SPEC_TIMELINE.md（時間線規格，輸出格式照它，另加下面的 k 欄位）。
連結：角色清單 ${W}/agg/char_registry.json（只連 page 為 true 的 id，變體卡連本體）；非角色條目 ${W}/agg/entities_draft.json。連結寫 [[c1002]]、[[e-kyubey|丘比]] 或 [[x:日文名]]。事件的 who 欄放角色 id 或 e- 條目 id。
可參考：角色頁 ${W}/content/pages/c*.json、條目頁 ${W}/content/pages/e-*.json（各頁 story 小節有經過與時間），劇情單元標題 ${W}/content/stories.json。
查證：原始劇本 /home/user/corpus_dd/（日文，用 Grep，記得 head_limit）。出處標記用原文的 6 位場景編號，例如 {{src:1011-01 101101-3|引文}}。
排序鍵 k（每個事件必填，數字）：網站會把同一時代的幾份檔案依 k 合併排序，所以 k 要照下面的尺度給，同一時間點的事件 k 相同也可以，順序照你排的。
重要：不要在回覆、指令或檔案裡大段抄錄劇本原文，引文 10–40 字。事件多，分批寫：每寫完約 60–100 條就存一份暫存 JSON（${O}/_parts/<檔名>.<批號>.json，內容是 ev 陣列），最後用 python 合成正式檔並 json.dump（ensure_ascii=False, indent=1）。開始前先 ls ${O}/_parts/，有之前中斷留下的同名暫存就沿用、只寫缺的。
寫完跑 python3 /home/user/tools/tl_check.py <輸出檔>，修到 FIELD 沒有錯、lint 沒有問題（日文引文裡的字不算簡體字）。`
const ITEMS = {
  history: { files: ['history'], era: 'history', t: '魔法少女的歷史', k: 'k＝西元年（例：-2000、1431、1868）；只知道「某個時代」的取該時代的大約年份；神話或年代完全不明的放最前面（k 用 -10000 起往上排）。',
    extra: '這份素材包含遠古（ancient）、歷史上的魔法少女（history）與 Puella Historia（ph）的事件，全部寫進同一個時代 history，導言要交代魔法少女與丘比自古以來的關係。' },
  other_world: { files: ['other_world'], era: 'other_world', t: '另一個世界：見瀧原與其他時間軸', k: 'k＝在這個時代內的順序號（1、2、3…，可用小數插入）。',
    extra: '這是神濱以外的世界線（《魔法少女小圓》本篇的見瀧原、焰的時間輪迴等）。注意區分不同的時間軸與世界線，在 w 寫清楚是哪一條。' },
  scene0: { files: ['scene0'], era: 'scene0', t: 'Scene0：另一個神濱', k: 'k＝在這個時代內的順序號（1、2、3…，可用小數插入）。', extra: '' },
  part1: { files: ['part1'], era: 'part1', t: '第一部：神濱的魔法少女', k: 'k＝第一部的章節編號加小數（第3章中段 → 3.5；序章 0；某章之後、下一章之前的支線或角色劇情事件用中間值）。第一部結束後、第二部開始前的事件用 12.9 之類大於最終章的值。',
    extra: '' },
  pre_story_a: { files: ['pre_story_a'], era: 'pre_story', t: '故事開始之前', k: 'k＝相對主線第一部開始（環彩羽來到神濱）的年數，用負數：十年前 -10、三年前 -3、半年前 -0.5、一個月前 -0.08、一週前 -0.02。只知道「小時候」的，依年齡推算（角色當時幾歲、現在幾歲）。',
    extra: '這是「故事開始之前」時代的前半份素材（後半份由下一位寫手處理，他會讀你的檔案並合併重複，所以你只管寫好自己這份）。導言 md 寫這個時代的整體背景：各地魔法少女簽約、結成隊伍、失去同伴、神濱的勢力分布在主線開始前是什麼樣子。' },
  pre_story_b: { files: ['pre_story_b'], era: 'pre_story', t: '故事開始之前', k: 'k＝相對主線第一部開始（環彩羽來到神濱）的年數，用負數：十年前 -10、三年前 -3、半年前 -0.5、一個月前 -0.08、一週前 -0.02。只知道「小時候」的，依年齡推算。',
    prev: 'pre_story_a', extra: '' },
  part2_a: { files: ['part2_a'], era: 'part2', t: '第二部：集結的百禍', k: 'k＝第二部的章節編號加小數（第4章中段 → 4.5）。第二部之後的故事（後日談、最終章等）用 100 以上的值並在 w 寫清楚。',
    extra: '這是第二部時代的前半份素材（後半份由下一位寫手處理，他會讀你的檔案並合併重複）。時代標題若你查到更合適的第二部正式副標，可以改。導言 md 寫第二部的整體背景。' },
  part2_b: { files: ['part2_b'], era: 'part2', t: '第二部', k: 'k＝第二部的章節編號加小數（第4章中段 → 4.5）。第二部之後的故事（後日談、最終章等）用 100 以上的值並在 w 寫清楚。',
    prev: 'part2_a', extra: '' },
  event_a: { files: ['event_a'], era: 'event', t: '活動劇情', k: 'k＝活動事件在劇中時間的相對位置，用和主線對照的尺度：第一部期間 1–12（約對應第一部章節）、第一部與第二部之間 13–19、第二部期間 20–35（20＋第二部章節）、第二部之後 40 以上、時間完全不明的 90 起依活動推出順序排。',
    extra: '這是活動劇情時代的前半份素材。活動彼此大多獨立，事件以「哪個活動、發生什麼」為主，w 寫活動名與活動內的時間點。導言 md 寫活動劇情在整個故事中的位置（哪些是正史、哪些是 IF 或搞笑）。' },
  event_b: { files: ['event_b'], era: 'event', t: '活動劇情', k: 'k＝活動事件在劇中時間的相對位置，用和主線對照的尺度：第一部期間 1–12、第一部與第二部之間 13–19、第二部期間 20–35（20＋第二部章節）、第二部之後 40 以上、時間完全不明的 90 起依活動推出順序排。',
    prev: 'event_a', extra: '' },
}
const ERA_LIST = 'history（k＝西元年）、other_world、scene0（這兩個 k＝時代內順序號）、pre_story（k＝相對主線開始的年數，負數）、part1（k＝第一部章節）、part2（k＝第二部章節，之後 100 以上）、event（k＝與主線對照的尺度，見 ' + O + '/event_a.json 的實際值）'
const ONE = (name) => {
  const it = ITEMS[name]
  const prev = it.prev ? `
這是同一時代的後半份素材。前半份已由上一位寫手寫成 ${O}/${it.prev}.json（整份讀完，看他用的 k 值、寫法與已收的事件）。
- 你的事件若和前半份是同一件事：不要再寫一條，改把你的新細節或出處補進前半份那一條（直接修改 ${O}/${it.prev}.json，改完用 tl_check.py 檢查它）。
- 你的檔案只放前半份沒有的事件，k 用同一套尺度，網站會把兩份依 k 合併。
- 你的檔案 md 欄寫空字串，t、r 照前半份；若你的素材讓前半份的導言明顯不完整，可以補寫前半份的 md。` : ''
  return `${COMMON}

任務：時間線，時代 ${it.era}，素材份 ${name}。
素材：${P}/${name}.jsonl（原始事件，整份讀完），${P}/${name}.units.json（相關劇情單元的時間判斷與摘要）。
建議標題 t：「${it.t}」。
排序鍵：${it.k}
${it.extra}${prev}
輸出：${O}/${name}.json（era 欄寫 "${it.era}"）。
最後只回一行：OK ${name} era=${it.era} events=<n>`
}
const UNKNOWN = `${COMMON}

任務：時間線的最後一份「時間不明的事件」，加寫整條時間線的總導言。
素材：${P}/unknown.jsonl（閱讀員判斷不出時代的事件，整份讀完）、${P}/unknown.units.json。
已寫好的各時代檔案在 ${O}/*.json（history、other_world、scene0、pre_story_a/b、part1、part2_a/b、event_a/b），需要時讀它們的 k 值與事件，判斷你的事件該放哪裡。
1. 每個事件回原文或角色頁查證後，歸到一個時代並給該時代尺度的 k：${ERA_LIST}。和已有事件重複的，把新細節補進那個時代檔案的對應事件（直接修改，改完跑 tl_check.py），不要再寫一條。真的無法判斷時代的，era 用 misc。
2. 輸出 ${O}/unknown.json：格式同其他時代檔，era 寫 "unknown"，t「時間不明的事件」，md 寫空字串，每個事件多一個欄位 "e"（歸到的時代 id 或 misc）。
3. 寫整條時間線的總導言（3–5 段，《時間簡史》文風：魔法紀錄的時間怎麼讀、正史與 IF、各時代一句話導覽），存成 ${O}/intro.json：{"intro": "<Markdown>"}，並用 tl_check.py 的方式自查（可把它包成 {"era":"x","t":"x","r":"x","md":intro,"ev":[]} 暫存後檢查）。
最後只回一行：OK unknown events=<n> placed=<歸到時代的數量> misc=<misc 數量>`
const items = args.items || []
const res = []
for (const name of items) {
  const r = name === 'unknown'
    ? await agent(UNKNOWN, { label: 'tl:unknown', phase: 'Timeline', effort: EFFORT })
    : await agent(ONE(name), { label: `tl:${name}`, phase: 'Timeline', effort: EFFORT })
  res.push(r)
  if (String(r || '').startsWith('STOPPED')) { log('STOP_QUEUE found: queue stopped at a handoff'); break }
}
return items.slice(0, res.length).map((n, i) => `${n}: ${res[i] ? String(res[i]).slice(0, 200) : 'FAILED'}`)
