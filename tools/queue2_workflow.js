export const meta = {
  name: 'magireco-queue2',
  description: 'One agent at a time: strongest ranking (3 analysts + synthesizer), then entity pages in batches',
  phases: [ { title: 'Power', detail: '3 analysts then 1 synthesizer' }, { title: 'Entities', detail: 'entity page writers, a batch each' } ],
}
const EFFORT = 'high'
const W = '/home/user/work'
const GATE = `第一步（一定要先做）：用 Bash 執行 test -f /home/user/work/STOP_QUEUE && echo STOP。如果印出 STOP，什麼都不要讀、不要寫，只回一行 STOPPED。沒有印出就照下面的任務做。\n\n`
const COMMON = GATE + `背景：「魔紀考據錄」是面向考據粉絲、公開給大眾的魔法紀錄（マギアレコード）劇情考據百科，文字像面向民眾的《時間簡史》。
動筆前必讀：${W}/STYLE.md（文風、範圍、考據紀律、標記語法、用字）。
連結：角色清單 ${W}/agg/char_registry.json（只連 page 為 true 的 id，變體卡連本體）；非角色條目 ${W}/agg/entities_draft.json（id、kind、name、jp、keys、page）。連結寫 [[c1002]]、[[e-kyubey|丘比]] 或 [[x:日文名]]。專題文章沒有連結語法，提到時寫「詳見專題〈標題〉」。
已寫好的內容：角色頁 ${W}/content/pages/c*.json（174 頁），專題 ${W}/content/articles/*.json。劇情單元標題查 ${W}/content/stories.json。
查證：原始劇本 /home/user/corpus_dd/（日文，用 Grep，記得 head_limit）。出處標記用原文的 6 位場景編號。
自我檢查：python3 /home/user/tools/check_page.py <檔案> [--part]，寫完一定要跑並修到沒有問題（日文引文裡的字不算簡體字）。
重要：不要在回覆、指令或檔案裡大段抄錄劇本原文，引文 10–40 字。篇幅大時分節存暫存 .md、每寫完一節就存檔，再用 python 組成 JSON 並 json.dump。開始前先 ls 暫存目錄，有之前中斷留下的就沿用、只寫缺的。`
const ANALYST = (k) => `${COMMON}

任務：最強論的第 ${k}/3 位分析者。先讀 ${W}/SPEC_POWER.md（題目、維度、分層要求）。
你的素材：${W}/plan/power_pages_${k}.md（全部角色分成三份，這是第 ${k} 份：每位的願望、固有魔法、魔女化身、魔女與「戰力評估」小節），整份讀完。另外用角色 id 或名字 Grep ${W}/agg/feats.md（閱讀筆記的戰力表現，含出處），需要時讀角色頁 JSON 的 magic、battle、potential 小節。關鍵交手紀錄與能力規模回原文確認。
產出：一份分析筆記，寫到 ${W}/content/articles/_parts/strongest.analyst${k}.md：
1. 這份名單裡每位值得入榜的角色（一般戰力也要列，但可以幾位一行）：建議層級（S 概念級／A 世界・因果級／B 城市・戰略級／C 頂尖戰鬥員／D 一般戰力，可自訂更細）、四個維度（正面戰鬥、能力規模、可靠性與限制、特殊狀態加成）各一句、最關鍵的證據一兩條（附出處標記）。
2. 這份名單中有意義的對決或情境（固有魔法相剋、條件決定勝負）。
3. 粉絲常見但文本不支持的說法（如果素材裡看得到）。
4. 非角色的強大存在（魔女、Eve、謠等）若在這份素材中出現，也列出（id 用 x:日文名）。
每寫完一部分就存檔。最後只回一行：OK analyst${k} chars=<字數> entries=<入榜人數>`
const SYNTH = `${COMMON}

任務：最強論的綜合者。先讀 ${W}/SPEC_POWER.md（輸出格式照它），以及 ${W}/plan/articles_plan.json 的 "notes"。
三位分析者各負責三分之一的角色，筆記在 ${W}/content/articles/_parts/strongest.analyst1.md、analyst2.md、analyst3.md，整份讀完。需要時 Grep ${W}/agg/feats.md、${W}/plan/power_pages_*.md，或讀角色頁。
把三份合成一篇「理論上誰最強」，輸出到 ${W}/content/articles/strongest.json（slug strongest、cat power、o 1、t「理論上誰最強」；tiers、secs 照規格）。三份的層級標準可能不一致，要統一尺度；跨份比較時（例如不同份的兩位概念級角色）回原文查證。各層理由與條件決定論、常見誤解、結論要寫完整。tiers 的每位成員 md 一兩句、附出處。
分節暫存在 ${W}/content/articles/_parts/strongest.<小節>.md。寫完跑 check_page.py --part。最後只回一行：OK strongest chars=<總字數> tiers=<層數> members=<入榜數>`
const ENT = (es) => `${COMMON}

任務：連續寫 ${es.length} 個設定條目頁（規格與文風只需讀一次）。先讀 ${W}/SPEC_ENTITY.md（條目頁結構、各類別的小節組合、篇幅）。
${es.map((e, i) => `${i + 1}. ${e.name}（${e.jp}，id ${e.id}，類別 ${e.kind}）→ 輸出 ${W}/content/pages/${e.id}.json
   事實彙整 ${W}/facts/${e.id}.md（${Math.round(e.size / 1000)}KB，整份讀完）${e.cov && e.cov.length ? `\n   已有專題深入寫過：${e.cov.join('；')}。這頁寫精簡版：概要、資訊欄、設定細節要完整，長篇的經過與分析一兩段帶過並寫「詳見專題〈…〉」，不要重寫一遍。` : ''}`).join('\n')}
開始前先看各輸出檔是否已存在：已存在且 check_page.py 通過的就跳過。暫存 .md 放 ${W}/content/parts/<id>.<小節>.md。
寫完每頁跑 python3 /home/user/tools/check_page.py <頁面> 修到沒有問題。最後每頁一行：OK <id> chars=<總字數> secs=<小節數> rel=<關係數>`
const items = args.items || []
const res = []
for (const it of items) {
  if (it.power) {
    let ok = true
    for (const k of [1, 2, 3]) {
      if (it.skip && it.skip.includes(k)) continue
      const r = await agent(ANALYST(k), { label: `power:analyst${k}`, phase: 'Power', effort: EFFORT }); if (!r || String(r).startsWith('STOPPED')) { ok = false; break }
    }
    res.push(ok ? await agent(SYNTH, { label: 'power:synth', phase: 'Power', effort: EFFORT }) : 'STOPPED')
  } else {
    res.push(await agent(ENT(it.ents), { label: `ent:${it.ents.map(e => e.id).join('+')}`.slice(0, 80), phase: 'Entities', effort: EFFORT }))
  }
  if (String(res[res.length - 1] || '').startsWith('STOPPED')) { log('STOP_QUEUE found: queue stopped at a handoff'); break }
}
return items.slice(0, res.length).map((it, i) => `${it.power ? 'strongest' : it.ents.map(e => e.id).join('+')}: ${res[i] ? String(res[i]).slice(0, 200) : 'FAILED'}`)
