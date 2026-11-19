export const meta = {
  name: 'magireco-queue',
  description: 'Paced queue: character pages and feature articles, ONE agent at a time (paced to avoid hitting the usage limit)',
  phases: [
    { title: 'Write', detail: 'section writers, single writers, article writers' },
    { title: 'Edit', detail: 'editor merges main-cast section parts' },
  ],
}
const W = '/home/user/work'
// 2026-11-18 起：工作階段模型 Opus 5.5，代理思考程度 high（使用者指定）
const EFFORT = 'high'
const COMMON = `背景：「魔紀考據錄」是面向考據粉絲、公開給大眾的魔法紀錄（マギアレコード）劇情考據百科。文字像面向民眾的《時間簡史》。
動筆前必讀：/home/user/work/STYLE.md（文風、範圍、考據紀律、標記語法、用字）與 /home/user/work/SPEC_CHAR.md（角色頁結構與各節要求）。
連結與名稱：
- 角色清單 /home/user/work/agg/char_registry.json（id、name、jp、aliases；只連 page 為 true 的 id，變體卡連本體）。
- 非角色條目 /home/user/work/agg/entities_draft.json（id、kind、name、jp、keys、page）。連結寫 [[c1002]]、[[e-kyubey|丘比]] 或 [[x:日文名]]（x: 後面用該條目 keys 裡的原文）。rel 的 to 用 id。
- 劇情單元標題可查 /home/user/work/content/stories.json。
查證：原始劇本 /home/user/corpus_dd/（日文，用 Grep，記得 head_limit）。
自我檢查工具：python3 /home/user/tools/check_page.py <檔案> [--part]，會列出無法解析的連結、沒有場景編號的出處、疑似簡體字、禁用句式；寫完一定要跑，把問題修掉（日文引文裡的字不算簡體字）。
重要：
- 不要寫 apps 欄位（出場劇情之後由程式填）。
- 不要在回覆、指令或檔案裡大段抄錄劇本原文；出處引文照規格 10–40 字即可。
- 篇幅大時分次寫：先把各節 Markdown 存成 /home/user/work/content/parts/ 下的暫存 .md（檔名用「<id>.<分段>.<小節>.md」），**每寫完一節就存檔**，再用 python 組成 JSON 並 json.dump，避免一次輸出過長。
- 續寫：開始前先用 ls 看 /home/user/work/content/parts/ 有沒有你這份工作的暫存 .md（之前因用量上限中斷留下的）。有的話先讀，確認內容完整就沿用，只寫缺的小節，不要從頭重來。`
const files = (c) => (c.files && c.files.length) ? c.files.join('、') : '（找不到她專屬的角色劇情檔；請用日文名 Grep character_story/ 與 costume_story/）'
const SINGLE = (c) => `${COMMON}

你負責 ${c.name}（${c.jp}，id ${c.id}）的角色頁，輸出到 ${c.out}。
素材：
- 事實彙整 ${c.digest}：整份讀完（分段 Read）。每條事實前的 [cNNN] 是來源分塊，可用來判斷時間先後與劇情類別（c000–c040 主線、c041–c045 Scene0、c046–c089 角色劇情、c090–c095 服裝劇情、c096–c179 活動、c180–c181 鏡界、c182–c185 登入劇情）。
- 她自己的劇情檔：${files(c)}。親自讀過，願望、契約、固有魔法多在這裡。
${c.mode === 'variant' ? `- 這是變體條目，本體是 ${c.base}（${c.baseName}）。事實記在本體的彙整 ${c.digest} 裡，請從中挑出跟這個型態有關的（Scene0 變體看 [c041]–[c045]；其他變體用型態名稱 Grep 彙整與原文），再 Grep 原文補足。頁面重點寫這個型態的由來、與本體的差異、出場劇情與揭露的設定，本體的一般資料連到 [[${c.base}]] 即可。篇幅依素材量。\n` : ''}寫完跑 check_page.py 修到沒有問題。最後只回一行：OK ${c.id} chars=<總字數> secs=<小節數> rel=<關係數>`
const PART = (c, p) => {
  const role = {
    core: `你是「核心設定」寫手。寫 tag、alias、info（照規格各列），以及 secs：overview（概要初稿）、wish（願望與契約）、magic（固有魔法）、battle（戰鬥與魔女化身）、power（戰力評估）、potential（未現的可能）、notes（考據筆記，沒有就省略）。輸出格式 {"tag":"…","alias":"…","info":[[…]],"secs":[{"id":"overview","t":"概要","md":"…"}, …]}。願望、契約、固有魔法要親自讀她的角色劇情檔確認，並附日文原文引文。`,
    person: `你是「性格與細節」寫手。寫 secs：person（性格與喜好）、details（設定細節，條列、按小主題用粗體小標分組，把素材裡所有零碎事實都收進來，每條掛出處，寧多勿少）、notes（考據筆記：未解之謎、矛盾、伏筆、名字由來等，沒有就省略）。輸出格式 {"secs":[…]}。`,
    rel: `你是「關係」寫手。寫 rel：列出所有有實質互動或設定關聯的對象，重要的放前面，每條 md 寫兩三句具體內容（關係的內容、經過與變化），重要的掛出處。主要角色常有 30–80 條。輸出格式 {"rel":[{"to":"c1015","ty":"妹妹","md":"…"}]}。`,
    life: `你是「性格、細節與關係」寫手。寫 secs：person（性格與喜好）、details（設定細節，條列、粗體小標分組，所有零碎事實都收、每條掛出處）、notes（考據筆記，沒有就省略），以及 rel（所有有實質互動或設定關聯的對象，每條兩三句具體內容）。輸出格式 {"secs":[…],"rel":[…]}。`,
  }
  const story = `你是「經歷」寫手之一，負責範圍 ${p.label}。把這個範圍內她的經歷按劇中時間寫成敘事，用 ### 小標分段（例如「第一部 第三章：…」「活動〈…〉」），交代因果，主要事件掛出處；活動劇情各寫一兩句重點，揭露設定的要寫清楚。只寫這個範圍，其他範圍由別的寫手負責。同範圍的時間線事件可在 ${c.timeline} 用 Grep 找（行首的 [cNNN] 是分塊）。輸出格式 {"range":"${p.label}","md":"### …\\n…"}。`
  return `${COMMON}

這是 ${c.name}（${c.jp}，id ${c.id}）的角色頁。她的素材太多，一位寫手讀不完，所以分給多位寫手，各寫一部分，最後由編輯合併。
${p.key.startsWith('story') ? story : role[p.key]}
你的素材：${p.path}（從她的事實彙整切出來的部分，整份讀完）。完整彙整在 ${c.digest}，需要時 Grep。她的劇情檔：${files(c)}。
輸出到 ${p.out}。寫完跑 python3 /home/user/tools/check_page.py ${p.out} --part 修到沒有問題。最後只回一行：OK ${c.id}.${p.key} chars=<字數>`
}
const EDIT = (c) => `${COMMON}

你是 ${c.name}（${c.jp}，id ${c.id}）角色頁的編輯。她的頁面分給多位寫手寫，成果在：
${c.parts.map(p => `- ${p.key}${p.label ? '（' + p.label + '）' : ''}：${p.out}`).join('\n')}
任務：合併成完整的角色頁，輸出到 ${c.out}（結構照 SPEC_CHAR.md）。
1. 用 python 腳本讀各部分組合成頁面，不要手打整份 JSON。tag、alias、info 取自 core；secs 順序：overview、wish、magic、battle、story（經歷）、person、details、power、potential、notes；rel 取自 rel 或 life；relAfter 設 "person"。
2. story：把各經歷段的 md 依時間順序串成一個「經歷」小節，刪掉段與段之間重複的敘述，必要處補一句銜接。
3. 讀完全部經歷後，改寫 overview（2–4 段），讓它涵蓋全劇最關鍵的轉折，讓沒玩過的人讀完就懂她為什麼重要。
4. 刪除各節之間的重複（例如 wish 與 story 都詳寫了契約經過，就留在 wish，story 一句帶過並保留出處）；檢查各節之間有沒有矛盾，矛盾時 Grep 原文查證後統一。不要刪減細節，details 與 rel 寧多勿少。
5. 修改個別小節時用 python 或 Edit 局部修改。
6. 跑 python3 /home/user/tools/check_page.py ${c.out} 修到沒有問題。
最後只回一行：OK ${c.id} chars=<總字數> secs=<小節數> rel=<關係數>`
const one = async (c) => {
  if (c.mode !== 'multi') return agent(SINGLE(c), { label: `char:${c.id}`, phase: 'Write', effort: EFFORT })
  const todo = c.parts.filter(p => !p.done)
  for (const p of todo) { const r = await agent(PART(c, p), { label: `${p.key}:${c.id}`, phase: 'Write', effort: EFFORT }); if (!r) return null }
  return agent(EDIT(c), { label: `edit:${c.id}`, phase: 'Edit', effort: EFFORT })
}
// compact args: {id,name,jp,mode,files,base?,baseName?,parts?:[[key,label],...]} -> full job
const expand = (c) => {
  const j = { ...c, out: `${W}/content/pages/${c.id}.json` }
  j.digest = c.mode === 'variant' ? `${W}/facts/${c.base}.md` : `${W}/facts/${c.id}.md`
  if (c.mode === 'multi') {
    j.timeline = `${W}/facts_split/${c.id}/timeline.md`
    j.parts = (c.parts || []).map(([key, label, done]) => ({ key, label: label || '', done: !!done, path: `${W}/facts_split/${c.id}/${key}.md`, out: `${W}/content/parts/${c.id}.${key}.json` }))
  }
  return j
}
const ART_PROMPT = (slug) => `背景：「魔紀考據錄」是面向考據粉絲、公開給大眾的魔法紀錄（マギアレコード）劇情考據百科。專題文章是網站的門面，文字要像面向民眾的《時間簡史》：從問題出發，一步步把設定的全貌、規律和例外講清楚。《魔法少女小圓》本篇已知的基本設定不必詳述。

你負責專題文章 slug「${slug}」，輸出到 ${W}/content/articles/${slug}.json。

動筆前必讀：
1. ${W}/STYLE.md（文風、範圍、考據紀律、標記語法、用字）與 ${W}/SPEC_ARTICLE.md（專題結構與輸出格式）。注意：SPEC 裡寫的已寫好頁面路徑請改看 ${W}/content/pages/（角色頁 JSON，可讀其中 md；目前只有部分角色寫好，沒寫好的照樣用 [[c####]] 連結即可）。
2. ${W}/plan/articles_plan.json 的 "notes"（給所有專題寫手的整體提醒，十條都要遵守），以及 articles 裡 slug 為 ${slug} 的那一筆（用 python 取出）。cat、o、slug、t 照它；scope 是硬邊界：「不寫」列出的內容一兩句帶過、在文中寫該篇標題並把它的 slug 放進 see。
3. 本篇素材檔 ${W}/plan/art_src/${slug}.md：範圍、關鍵劇情單元、相關條目彙整路徑，以及 topic 屬於本篇的全部設定筆記。整份讀完（分段 Read）。

查證與補漏：
- topic 譯名很不統一，一定要用同義詞（中文各種譯名與日文原名）Grep ${W}/agg/mechanics_raw.jsonl 的 text 欄補漏；時間線事件在 ${W}/agg/timeline_raw.jsonl。
- 相關條目、角色的事實彙整在 ${W}/facts/<id>.md，需要時 Read 或 Grep。
- 原始劇本 ${W.replace('/work', '')}/corpus_dd/（日文，用 Grep，記得 head_limit）。關鍵規則、限制、例外與第一次揭露的場景一定要回原文確認，出處標記用原文的 6 位場景編號。
- 劇情單元標題可查 ${W}/content/stories.json。

連結：角色清單 ${W}/agg/char_registry.json（只連 page 為 true 的 id，變體卡連本體），非角色條目 ${W}/agg/entities_draft.json。連結寫 [[c1002]]、[[e-kyubey|丘比]] 或 [[x:日文名]]。

重要：
- 不要在回覆、指令或檔案裡大段抄錄劇本原文；引文 10–40 字並掛出處標記。
- 篇幅大，分次寫：先把各小節 Markdown 存成 ${W}/content/articles/_parts/${slug}.<小節id>.md，**每寫完一節就存檔**，再用 python 組成 JSON 並 json.dump，不要一次輸出整份。
- 續寫：開始前先用 ls 看 ${W}/content/articles/_parts/ 有沒有 ${slug}.*.md（之前因用量上限中斷留下的）。有的話先讀，確認內容完整就沿用，只寫缺的小節，不要從頭重來。
- 寫完跑 python3 /home/user/tools/check_page.py ${W}/content/articles/${slug}.json --part，把問題修到沒有（日文引文裡的字不算簡體字）。
最後只回一行：OK ${slug} chars=<總字數> secs=<小節數>`
// 小角色合併：一位寫手連續寫 2–3 位素材少的角色，省下每位寫手重讀規格的固定成本
const BATCH = (cs) => `${COMMON}

你負責連續寫 ${cs.length} 位素材較少的角色頁，一位寫完、檢查通過，再寫下一位（規格與文風只需讀一次）。
${cs.map((c, i) => `${i + 1}. ${c.name}（${c.jp}，id ${c.id}）→ 輸出 ${c.out}
   事實彙整 ${c.digest}（整份讀完）；她的劇情檔：${files(c)}（親自讀過，願望、契約、固有魔法多在這裡）`).join('\n')}
每條事實前的 [cNNN] 是來源分塊（c000–c040 主線、c041–c045 Scene0、c046–c089 角色劇情、c090–c095 服裝劇情、c096–c179 活動、c180–c181 鏡界、c182–c185 登入劇情）。
開始前先看各輸出檔是否已存在：已存在且 check_page.py 通過的就跳過（之前中斷時寫好的）。
每位寫完跑 check_page.py 修到沒有問題。最後每位一行：OK <id> chars=<總字數> secs=<小節數> rel=<關係數>`
// args.items: 角色 compact 物件（char_lanes.py 的格式）或 {"art":"slug"}
const items = args.items || []
// 一次只跑一個代理（11/19 校準：1 個代理 ≈ 每小時用掉窗口 15%）
const res = []
for (const it of items) {
  res.push(it.art ? await agent(ART_PROMPT(it.art), { label: `art:${it.art}`, phase: 'Write', effort: EFFORT })
    : it.batch ? await agent(BATCH(it.batch.map(expand)), { label: `batch:${it.batch.map(c => c.id).join('+')}`, phase: 'Write', effort: EFFORT })
    : await one(expand(it)))
}
return items.map((it, i) => `${it.art || it.id || it.batch.map(c => c.id).join('+')}: ${res[i] ? String(res[i]).slice(0, 160) : 'FAILED'}`)
