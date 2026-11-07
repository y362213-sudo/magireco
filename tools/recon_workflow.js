export const meta = {
  name: 'magireco-recon',
  description: 'Cross-batch reconciliation of registry entities per kind family: find duplicates split across batches, then adversarially verify each merge',
  phases: [
    { title: 'Reconcile', detail: 'one agent per family proposes merges, character mappings and fixes' },
    { title: 'Refute', detail: 'one skeptic per family tries to refute every merge and mapping' },
  ],
}
const BASE = (f) => `背景：「魔紀考據錄」（魔法紀錄劇情考據百科）的條目歸併。3850 個非角色 key 已分 15 批（依種類）各自歸併並查核，得到 3385 個條目。因為是分批做的，同一個東西可能散在不同批（例如某地點在地點批，又在雜項批或事件批出現一次；某 npc 的不同稱呼落在不同 npc 批）。現在要做跨批合併。
必讀：/home/user/work/SPEC_REGISTRY.md（條目欄位與 kind 定義）、/home/user/work/STYLE.md 的「術語統一」那一行。
本組：「${f.t}」，清單 /home/user/work/agg/reg/fam_${f.key}.tsv（${f.n} 個條目，依 jp 排序；欄位 uid、kind、name、jp、aliases、w=資料量、page、nkeys、前 3 個 key、short）。uid 形如 b02:e-xxx（批次:條目 id）。
程式依名字完全相同找到的跨批候選：/home/user/work/agg/reg/cand_${f.key}.json（只是一部分，大多數重複要靠你找）。
全部 3385 個條目的索引：/home/user/work/agg/reg/all_index.tsv（找跨種類的重複用，例如同一處地方被標成 organization 和 place）。
可操作角色登錄：/home/user/work/agg/char_registry.json。
查證工具：python3 /home/user/tools/entfacts.py 'b02:e-xxx' ['b07:e-yyy' ...] [--max N]，印出條目底下所有 key 的事實與關係。原始劇本 /home/user/corpus_dd/ 可 Grep（用 head_limit）。
不要在回覆或檔案裡大段抄錄劇本原文。`
const FAMS = args.fams
const res = await pipeline(
  FAMS,
  (f) => agent(`${BASE(f)}

你的任務：把整份 fam_${f.key}.tsv 從頭讀到尾（分多次 Read），找出指同一個東西卻分成多個條目的情況，以及其實是可操作角色本人的條目。特別注意：
- 同一人的不同稱呼（本名／暱稱／身分，例如「X的父親」「里見醫院院長」「パパ様」）、同一地點的不同寫法、同一組織的簡稱與全稱、同一事件的不同說法。
- 跨種類的重複：用 all_index.tsv Grep 本組重要條目（w ≥ 8）的 jp 和 name，看別組有沒有同一個東西。跨組重複也由你處理（keep 選資料量大或命名較好的那個）。
- 不同的東西絕不能合併（同名不同人、魔女與其使魔、組織與據點、某道具與其持有者）。每一筆合併都要用 entfacts.py 查過雙方的事實才能提出。
輸出寫到 /home/user/work/agg/reg/recon_${f.key}.json：
{"merge":[{"keep":"uid","drop":["uid",...],"name":"合併後的標準中文名（可省略，沿用 keep 的）","reason":"依據（含查到的關鍵事實）"}],
 "map":{"uid":"c1234"},
 "fix":{"uid":{"kind":"…","page":true,"name":"…","jp":"…","short":"…"}}}
fix 只放明顯錯誤（kind 錯、名字不是繁中或不合術語表、合併後資料量 ≥8 該有頁面等）。寫完用 python3 驗證 JSON 合法、所有 uid 都存在於 /home/user/work/agg/reg/combined.json、同一個 uid 不會出現在兩筆合併裡。最後只回一行：OK ${f.key} merges=<n> dropped=<被併掉的條目數> mapped=<n> fixes=<n>`,
    { label: `recon:${f.key}`, phase: 'Reconcile' }),
  (r, f) => r ? agent(`${BASE(f)}

另一位代理提出了本組的跨批合併方案：/home/user/work/agg/reg/recon_${f.key}.json（回報：${String(r).slice(0, 160)}）。你是懷疑者，任務是推翻錯的決定：
1. 對每一筆 merge，用 entfacts.py 查 keep 與每個 drop 的事實，判斷是不是真的同一個東西。只要有合理懷疑（不同人、不同時代、不同劇情的同名者、整體與部分、魔女與使魔、組織與據點），就把那個 drop 移出合併，寫進 "rejected":[{"keep","drop","reason"}]。
2. 對每一筆 map 到角色 c id 的，確認那真的是可操作角色本人，不是家人、同名者或變身後的魔女；錯的移到 rejected。
3. 檢查 fix 是否合理，不合理的刪掉。
4. 抽查本組 w 最大的 60 個條目，看有沒有明顯漏掉的跨批重複；確定的就補進 merge，並在 reason 開頭標「[補]」。
直接修改這個檔案（先備份成 recon_${f.key}.pre-refute.json），修完用 python3 驗證 JSON 合法、uid 都存在、同一 uid 不重複出現。最後只回一行：REFUTED ${f.key} kept_merges=<n> rejected=<n> added=<n> mapped=<n>`,
    { label: `refute:${f.key}`, phase: 'Refute' }) : null,
)
return FAMS.map((f, i) => `${f.key}: ${res[i] ? String(res[i]).slice(0, 200) : 'FAILED'}`)
