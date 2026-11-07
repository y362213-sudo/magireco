export const meta = {
  name: 'magireco-registry2',
  description: 'Registry normalization (resume): normalize batches that have no output yet, then verify and fix every batch',
  phases: [
    { title: 'Normalize', detail: 'only batches without an existing output' },
    { title: 'Verify', detail: 'one checker per batch audits merges, character mappings, kinds and names, fixing in place' },
  ],
}
const COMMON = (b) => `背景：這是「魔紀考據錄」（魔法紀錄劇情考據百科）的條目歸併工作。閱讀員讀完 186 塊劇本後，對同一個東西用了不同的 key，現在要把非角色的 x: key 歸併成標準條目。
必讀：
- /home/user/work/SPEC_REGISTRY.md（任務規格與輸出格式，嚴格照做）
- /home/user/work/STYLE.md 裡「術語統一」那一行（標準譯名）
本批：/home/user/work/agg/reg/${b.id}.tsv（種類組「${b.group}」，共 ${b.n} 個 key）。除了規格列出的欄位，還多三欄：
- cluster：程式依「去掉括號與空白後的名字相同」預先分的群，同群的 key 很可能是同一個東西，但仍要確認。
- hint：名字與可操作角色登錄表相符的角色 id（只是候選，要確認）。
- first：最早出現的分塊。
查證工具：
- python3 /home/user/tools/keyfacts.py 'x:某key' ['x:另一key' ...] [--max N]：印出筆記裡記在這些 key 底下的事實與關係，判斷是不是同一個東西時一定要用。事實很多的 key 用 --max 10 之類限制輸出量。
- 原始劇本 /home/user/corpus_dd/（日文，用 Grep 查，記得用 head_limit 限制行數）。
- 可操作角色登錄 /home/user/work/agg/char_registry.json（id、name、jp、aliases、page、base）。全部 key 清單 /home/user/work/agg/keys.tsv。
補充規則：
- 這批只是 15 批之一（依種類分批），同一個東西可能也出現在別批；跨批合併之後會另外處理。若你確定本批某個 key 和「不在本批」的某個 key 是同一個東西，可以在 map 裡寫 "本批key": "x:那個key"（目標用 keys.tsv 裡的原始 key 原文）。
- 可操作角色本人（含 Scene0、變體卡等）被寫成 x: key 時，map 到 char_registry 裡最貼切的 id。角色的家人、同學等是 npc，不要 map 成角色本人。
- id 前綴：魔女 e-witch-…、使魔 e-familiar-…、謠 e-uwasa-…、個別角色的魔女化身 e-doppel-<角色羅馬字>，其他 e-…。只用 a-z 0-9 -，用羅馬字或通行英文，好讀。
- name 用繁體中文（台灣用語），不要混入簡體字；人物名照劇中寫法翻成通行中文，沒有通行譯名就照字面並保守。jp 用日文正式名，不要括號注解。
- 不同的東西絕不能合併（例如同名但不同劇情的兩位 npc、某魔女與它的使魔、組織與其據點）。拿不準就分開。
- 重要：不要在回覆、指令或輸出檔裡大段抄錄劇本原文或歌詞。查證時讀原文即可，寫進檔案的只有你自己寫的簡短說明；寫 JSON 時用 python 腳本或 Write 工具一次寫出，不要把劇本內容貼進腳本。`
const NORM = (b) => `${COMMON(b)}

你的任務：完成這一批的歸併，輸出寫到 /home/user/work/agg/reg/${b.id}.json（格式照規格）。要逐一處理每一個 key，facts+refs 大的 key 和同 cluster 的 key 要用 keyfacts.py 查證。寫完用 python3 驗證：JSON 合法、每個輸入 key 恰好出現一次（不能同時在 map 和 entities，也不能出現在兩個條目）、id 唯一且格式正確。最後只回一行：OK ${b.id} entities=<n> pages=<n> mapped=<n>`
const VERIFY = (b, r) => `${COMMON(b)}

另一位代理已經完成本批歸併，結果在 /home/user/work/agg/reg/${b.id}.json（他的回報：${String(r).slice(0, 200)}）。你是查核者，任務是找錯並直接修正這個檔案（先備份成 ${b.id}.pre-verify.json）。逐項檢查：
1. 覆蓋：每個輸入 key 恰好有一個歸宿，沒有多出 TSV 裡沒有的 key。
2. 錯誤合併：同一條目的 keys 其實是不同東西。對每個含 2 個以上 key 的條目，用 keyfacts.py 查證（至少把 facts+refs 合計 ≥5 的都查過）。有錯就拆開。
3. 漏掉的合併：本批內明顯是同一個東西卻分成兩個條目（特別看 zh／jp 相近、指同一人的親屬稱呼，例如「X的父親」「X家的父親」「院長」）。
4. 角色對應：map 到 c id 的 key 是否真的是那位可操作角色本人；有沒有該 map 卻沒 map 的（對照 char_registry 的 name、jp、aliases）。
5. kind 是否正確；page 是否符合規則（facts+refs ≥8，或設定上重要）。
6. name 是否為繁體中文、符合術語表；jp 是否為日文正式名；short 是否 30–60 字、內容正確保守（跟 keyfacts 的事實對得上）。
7. id 唯一、只用 a-z 0-9 -、前綴符合規則。
修完重新用 python3 驗證 JSON 合法與覆蓋完整。最後只回一行：VERIFIED ${b.id} fixes=<改動數> split=<拆開數> merged=<合併數> remapped=<改對應數> entities=<n> pages=<n> mapped=<n>`
const res = await pipeline(
  args.batches,
  (b) => b.norm ? agent(NORM(b), { label: `norm:${b.id}`, phase: 'Normalize' }) : Promise.resolve(`EXISTING ${b.id}（先前已完成歸併，檔案覆蓋完整）`),
  (r, b) => r ? agent(VERIFY(b, r), { label: `verify:${b.id}`, phase: 'Verify' }) : null,
)
return args.batches.map((b, i) => `${b.id}: ${res[i] ? String(res[i]).slice(0, 200) : 'FAILED'}`)
