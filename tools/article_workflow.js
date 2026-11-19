export const meta = {
  name: 'magireco-articles',
  description: 'Write feature articles (world / systems / potential) for the lore wiki: one writer per article from articles_plan.json',
  phases: [
    { title: 'Write', detail: 'one writer per article: read material, grep the corpus, write JSON, lint' },
  ],
}
// 2026-11-18 起：工作階段模型 Opus 5.5，代理思考程度 high（使用者指定）
const EFFORT = 'high'
const W = '/home/user/work'
const PROMPT = (slug) => `背景：「魔紀考據錄」是面向考據粉絲、公開給大眾的魔法紀錄（マギアレコード）劇情考據百科。專題文章是網站的門面，文字要像面向民眾的《時間簡史》：從問題出發，一步步把設定的全貌、規律和例外講清楚。《魔法少女小圓》本篇已知的基本設定不必詳述。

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
const slugs = args.slugs || []
const res = await pipeline(slugs, (s) => agent(PROMPT(s), { label: `art:${s}`, phase: 'Write', effort: EFFORT }))
return slugs.map((s, i) => `${s}: ${res[i] ? String(res[i]).slice(0, 160) : 'FAILED'}`)
