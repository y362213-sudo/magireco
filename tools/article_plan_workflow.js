export const meta = {
  name: 'magireco-article-plan',
  description: 'Plan the feature-article list (world, systems, potential) for the lore wiki: three independent planners, then one synthesizer',
  phases: [
    { title: 'Plan', detail: 'three planners propose article lists from different angles' },
    { title: 'Synthesize', detail: 'merge into one plan with scope and material pointers per article' },
  ],
}
const BASE = `背景：這是「魔紀考據錄」，一個面向考據粉絲、公開給大眾的魔法紀錄（マギアレコード）劇情考據百科，文字要像面向民眾的《時間簡史》。《魔法少女小圓》本篇已知的基本設定不必詳述。
先讀：/home/user/work/STYLE.md、/home/user/work/SPEC_ARTICLE.md、/home/user/data-wt/HANDOFF.md 的第 1 節與 6.3 節（裡面有預想的專題清單，可增刪改）。
素材（都很大，請用 Grep 或分段 Read，不要整份貼出）：
- /home/user/work/plan/mech_topics.tsv：閱讀筆記記下的世界規則，依主題彙總（topic、條數、分塊、第一條內容）。完整內容在 /home/user/work/agg/mechanics_raw.jsonl（每行 chunk/topic/text/src/quote）。
- /home/user/work/plan/unit_reveals.tsv：617 個劇情單元各自揭露了哪些設定。
- /home/user/work/agg/timeline_raw.jsonl：時間線事件。
- /home/user/work/agg/reg/combined.json 的 entities：非角色條目（kind、name、jp、short、w=資料量）。
- 原始劇本 /home/user/corpus_dd/ 可 grep 確認。
專題分三類：cat=world（世界觀：地理、勢力、組織、城市、歷史、Scene0、鏡界等）、cat=systems（能力體系：願望與固有魔法、魔女化身、自動淨化、謠、調整、連結與 Magia、各種特殊變種與變身型態、記憶與魔力的傳承等）、cat=potential（劇情未出現但在特定條件下可能出現的型態與能力，全部明確標示為推測）。最強論與角色頁另有專案，不在這次範圍。
不要在回覆或檔案裡大段抄錄劇本原文。`
const ANGLES = [
  { key: 'world', t: '世界觀與歷史', d: '以「世界的樣貌」為主：城市與地理、勢力與組織的興衰、歷史上的魔法少女、Scene0 與鏡界等平行世界、丘比在本作的角色。找出素材多到值得獨立成篇、但預想清單漏掉的主題。' },
  { key: 'systems', t: '能力體系與特殊變種', d: '以「規則與例外」為主：魔法少女能力運作的規律、各種系統（自動淨化、謠、調整、連結、魔女化身）、所有特殊變種與型態（謠化、聖、究極、∞、惡魔、Eve 等）及其條件與代價。特別找出考據粉絲最在意的規則細節、矛盾與例外，並提出未現之形（cat=potential）的專題。' },
  { key: 'reader', t: '讀者動線與覆蓋檢查', d: '以「一般讀者會怎麼讀」為主：剛入坑的人需要哪幾篇導讀才能看懂其他頁面；同時當覆蓋檢查員：逐一掃過 mech_topics.tsv 條數最多的 300 個主題與 unit_reveals.tsv，確認每個重要設定都有一篇專題會負責寫到，列出容易被漏掉的設定。' },
]
phase('Plan')
const proposals = await parallel(ANGLES.map(a => () => agent(`${BASE}

你是專題規劃者之一，負責的角度：${a.t}。${a.d}
輸出寫到 /home/user/work/plan/proposal_${a.key}.json，格式：{"articles":[{"slug":"小寫英數連字號","cat":"world|systems|potential","t":"標題","s":"30字內一句話","scope":"這篇要涵蓋什麼、不涵蓋什麼（交給哪篇）","topics":["mech_topics.tsv 裡相關的 topic 原文，盡量列全"],"entities":["相關條目 id 或角色 c id"],"units":["關鍵劇情單元或場景編號"],"why":"為什麼值得獨立成篇","size":"預估字數"}],"gaps":["你發現容易漏掉的設定"]}。寫完用 python3 驗證 JSON 合法。最後只回一行：OK ${a.key} articles=<n>`,
  { label: `plan:${a.key}`, phase: 'Plan' })))
phase('Synthesize')
const syn = await agent(`${BASE}

三位規劃者從不同角度提出了專題清單：/home/user/work/plan/proposal_world.json、proposal_systems.json、proposal_reader.json（回報：${proposals.map(p => String(p).slice(0, 80)).join(' | ')}）。你是總編輯，任務是整合成最終清單：
- 合併重複、切分過大的題目、刪掉素材不足或與角色頁重疊太多的題目；確保 gaps 裡列出的設定都有負責的篇目。
- 每篇的 scope 要寫清楚邊界，避免兩篇寫同一件事；topics 要盡量完整（寫手會靠它找素材），可用 Grep 搜 mech_topics.tsv 補全同義主題。
- 給每篇排序 o（同 cat 內的閱讀順序，從導讀到深入）。
- 另外寫 path：建議新讀者的閱讀順序（5–10 篇）。
輸出寫到 /home/user/work/plan/articles_plan.json，格式：{"articles":[{"slug","cat","o","t","s","scope","topics":[],"entities":[],"units":[],"size"}],"path":[["a-slug","一句說明"]],"notes":"給寫手的整體提醒"}。寫完用 python3 驗證 JSON 合法、slug 唯一。最後只回一行：OK plan articles=<n> world=<n> systems=<n> potential=<n>`,
  { label: 'synthesize', phase: 'Synthesize' })
return { proposals, syn }
