# 條目登錄：非角色條目的歸併與命名

閱讀員們各自讀劇本時，對同一個東西可能用了不同的 key，例如 `x:キュゥべえ`、`x:キュウべえ`、`x:インキュベーター`。你的工作是把它們歸併成「標準條目」，並決定哪些條目值得有獨立頁面。

## 輸入
任務指示給你一個 TSV 檔，每列是一個 key：`key、facts（事實數）、refs（被關係與時間線引用次數）、chunks（出現在幾個分塊）、kind、jp（閱讀員寫的日文名，多個用 / 分隔）、zh（閱讀員寫的中文名）、sample（第一條事實的開頭）`。
另外可參考：
- `/home/user/work/agg/char_registry.json`（可操作角色，id 形如 c1001；**角色本人若被寫成 x: key，要對應回 c id**）
- `/home/user/work/roster.tsv`
- 原始語料 `/home/user/corpus_dd/`（日文），不確定兩個名字是不是同一個東西時用 Grep 查。

## 輸出
寫一個 JSON 檔到任務指示的路徑：
```json
{
  "entities": [
    {"id": "e-kyubey", "kind": "npc", "name": "丘比", "jp": "キュゥべえ", "aliases": ["孵化者", "インキュベーター", "QB"], "keys": ["x:キュゥべえ", "x:キュウべえ", "x:インキュベーター"], "page": true, "group": "npc", "short": "與少女簽約、使她們成為魔法少女的外星生命體。"}
  ],
  "map": {"x:環いろは": "c1001"}
}
```
- `id`：`e-` 加上小寫英數與連字號的英文或羅馬字代稱（例如 `e-doppel`、`e-auto-purification`、`e-wings-of-magius`、`e-kamihama`、`e-uwasa-name-less-ai`、`e-witch-gertrud`）。必須唯一、穩定、好讀，只用 `a-z 0-9 -`。
- `kind`：`npc`（非魔法少女角色或身分不明的人物，如家人、同學、丘比）、`witch`（魔女）、`familiar`（使魔）、`uwasa`（謠）、`doppel`（魔女化身，個別角色的魔女化身也算）、`organization`（組織、勢力、隊伍）、`place`（地點、建築、城市、區）、`concept`（設定概念、系統、現象）、`ability`（技能、術法、魔法名）、`item`（道具）、`event`（劇中事件，如某場戰役、某次祭典）、`term`（其他術語）。
- `name`：繁體中文標準譯名（照 `/home/user/work/STYLE.md` 的術語表）；`jp`：日文正式名。
- `keys`：歸併到此條目的所有原始 key（一個都不能漏）。
- `page`：這個條目值不值得有獨立頁面。原則：facts+refs 合計 ≥ 8，或者雖然少但在設定上很重要（例如某個核心系統、主要反派、主要地點）。其他的設 false，會只出現在辭典裡。
- `group`：對 npc 填 `npc`；其他留空字串。
- `short`：一句話說明（30–60 字，繁中），讓懸停預覽和辭典使用。根據 sample 和你的知識寫，不確定就寫得保守。
- `map`：如果某個 x: key 其實是可操作角色（c id），或其實就是另一個已列出的條目，放進 `map`（key → 目標 id）而不是新建條目。
- 每一個輸入的 key 都必須出現在某個條目的 `keys` 裡，或出現在 `map` 裡。facts+refs 只有 1–2 的長尾 key 也要處理：能歸併就歸併，不能就各自建一個 `page:false` 的條目。

寫完用 python3 驗證 JSON 合法，並檢查每個輸入 key 都有歸宿（寫一小段 python 比對）。最後回覆一行：`OK entities=<n> pages=<n> mapped=<n>`。
