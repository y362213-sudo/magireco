# 魔紀考據錄：工作交接文件

> 給接手的 Claude 工作階段：這份文件記錄使用者的完整需求、目前做到哪裡、所有設計決定，以及接下來每一步怎麼做。**先整份讀完再動手**，使用者不需要再重新說明。操作細節（還原環境、補跑筆記）見同分支的 `RESUME.md`。

---

## 1. 使用者的需求（原話整理）

使用者要做一個**面向考據粉絲的魔法紀錄（マギアレコード）網站**，素材是 `main` 分支上傳的「魔紀七年遊戲文本」RAR 分卷（遊戲七年份的劇本 JSON）。要求：

- **首要考慮交互順暢度**：不只是實際反應時間，而是「方便操作」這個意義上的順暢。
- 網站內容包含：
  - **世界觀**
  - **時間線**：世界觀每個時間點發生什麼事件
  - **所有能力體系**和**特殊變種**
  - **每個角色的百科頁**，細到「跟誰有聯繫」「任何文本提過的設定」
  - **所有角色的固有魔法**
  - **理論上誰最強**
  - **劇情未出現但可能在特定情況下出現的型態、能力**
- 《魔法少女小圓》本篇已經知道的東西**不用特地詳細**。
- 文字書寫要**像一本面向民眾的《時間簡史》**。
- 網站要有**簡繁切換**功能。
- 這不是玩具，**會公開給大家實際體驗**。**額度消耗不是問題，請盡你所能**（工作階段開著 ultracode：多代理、徹底、要交叉查證）。

之後對話中追加的共識：
- 中間資料存到 `data` 分支，以後加新主題時不用重讀劇本（使用者同意）。
- 以後可能加**方向完全不同的主題**，例如**角色之間的百合線**。計畫是做一輪「定向補讀」，**多個主題合併成一輪**（每輪 3–5 個性質相近的主題，例如情感互動、稱呼與暱稱、約定與承諾），再加上用程式統計同場次數、互稱方式、對話往來。使用者覺得合併做省時間，但**還沒正式下令開始**，也還沒給主題清單。百合線要用考據方式寫：分清「文本明說／強烈暗示／粉絲解讀」，每個判斷附原文出處。
- 使用者有兩個 Claude 帳號，可能把倉庫轉移到另一個 GitHub 帳號再接著做（這份文件就是為此寫的）。
- 使用者會用繁體或簡體中文發問；**用使用者當下使用的字體回答**。
- **跟使用者說時間一律用台灣時間（UTC+8）**。
- 用量要**平均消耗**：一個 5 小時窗口約用 4 小時，不要一次開大量代理。細節與教訓見 **2.7 用量管理（必讀）**。

---

## 2. 目前進度（寫這份文件時）

| 階段 | 狀態 |
|---|---|
| 解壓與抽取劇本 | ✅ 完成。`corpus/`（約 912 萬字，已去重） |
| 切塊 | ✅ 186 塊（c000–c185，每塊約 5.5 萬字） |
| 第一輪閱讀筆記 | ✅ **186/186 完成**（2026-11-06）。合計約 6.3 萬條事實、1.38 萬筆實體條目。`tools/check_notes.py` 全數通過 |
| 角色登錄表 | ✅ `work/char_registry.json`（223 張卡 → 174 頁，49 張併入本體） |
| 網站前端與建置腳本 | ✅ 骨架完成，在 `site-wiki` 分支的 `site/` |
| 寫作規格 | ✅ `work/STYLE.md`、`work/SPEC_*.md` |
| 條目歸併、事實彙整 | ✅ 完成（2026-11-06）。3850 個 x: key → 3344 個非角色條目（622 個有頁），加上 174 位角色 = `content/entities.json` 3518 筆、796 頁。事實彙整 `work/facts/*.md` 3504 份 |
| 撰寫角色頁、條目、專題、時間線 | ⏳ **2026-11-21 19:35（台灣）**：**角色頁 174/174 全部完成**（主角群 32、一般角色 130、變體 12，`content/pages/`）；專題 world **25/25**、systems **28/28**。未開始：potential 8 篇（角色頁已齊，可以寫）、最強論、條目頁 622、時間線、固有魔法表、首頁、辭典、查核、建置發布。預覽頁（私人 Artifact）：https://claude.ai/artifact/WCeREzxFzvbiQwEew8rfJV |
| 查核、建置、發布 | ⬜ 未開始 |

**下一步**：見 **2.8 目前停點與續跑方式**（2.5、2.6 是較早的紀錄，做法仍適用）。

---

## 2.5 撰寫階段：目前狀態與續跑方式（2026-11-07 08:20 停在這裡）

**狀態**
- 完成頁面在 `content/pages/<id>.json`（6 頁），主角群各寫手的分段在 `content/parts/<id>.<part>.json`。
- 主角群（32 位，素材 >13 萬位元組）用「多寫手＋編輯」：core（核心設定）、story1..N（經歷依分塊範圍切）、life 或 person＋rel、最後 edit 合併。剩 26 位、64 份分段；其中 c1006 美冬、c1007 燈花、c1021 結菜、c2002 曉美焰 的分段已齊，只差編輯。
- 其餘 130 位單一寫手（mode single）、12 位變體卡（mode variant，事實記在本體彙整裡）都還沒開始。
- 寫完的頁面還沒填 `apps`（出場劇情），建置前用 `work/agg/apps.json` 由程式填入。
- 所有排程已取消。

**續跑步驟（新工作階段）**
1. 照 RESUME.md 還原環境（含 content/、work/facts_split/）。
2. `python3 tools/char_lanes.py 6 --mode multi`：每行是一條工作流的 args（已完成的頁與分段自動標記跳過）。
3. 工作流腳本是 `tools/char_pages_workflow.js`。Workflow 工具的 scriptPath 只認它自己產生的路徑，所以第一次要把檔案內容當 `script` 參數傳入，之後用它回傳的 scriptPath 重複呼叫，`args` 帶上一步的那一行。
4. 主角群做完後依序 `--mode single`、`--mode variant`；再做條目頁（work/SPEC_ENTITY.md，622 頁，小條目建議幾個一組給一位寫手）、專題（依 articles_plan.json）、時間線等。
5. 檢查：`python3 tools/check_page.py <頁面> [--part]`（連結解析、出處場景編號、簡體字、禁用句式；已含兩岸通用字白名單）。
6. 備份：`nohup bash tools/autobackup.sh &`（每 10 分鐘把 /home/user/work/content 等推到 data 分支）；工作者程序重啟後要重開。

**用量經驗**：一個 5 小時窗口約可完成 25 位寫手代理（每位約 40–65 萬 tokens）。主角群剩約 70 位代理（含編輯），一般角色＋變體約 140 位。撞到上限時失敗的代理不會留下檔案（偶爾已寫完才失敗，重跑前先看檔案在不在）。

## 2.6 第二輪撰寫（2026-11-18 起，新工作階段）

**模型與思考程度（使用者指定）**：工作階段用 **Opus 5.5**，所有寫手代理思考程度 **high**。工作流腳本裡用 `const EFFORT = 'high'` 傳給每個 `agent()`；模型沒有寫死，跟隨工作階段，所以接手時工作階段也要選 Opus 5.5。2.5 節「一個 5 小時窗口約 25 位寫手」是舊設定下測的，這一輪要重新觀察。

**這一輪的順序（使用者同意的「先做能看的骨架」方案）**
1. 主角群剩下的 26 位（multi 模式，約 64 份分段＋26 位編輯）。
2. 同時寫世界觀 25 篇、能力體系 28 篇專題（`articles_plan.json` 裡 cat 為 world、systems 的 53 篇）。專題的素材是筆記與事實彙整，不依賴角色頁，寫完就是完整版；之後補角色頁不用回頭重寫。
3. 之後：一般角色（single）、變體（variant）、未現之形 8 篇（cat=potential，要等角色頁的「未現的可能」）、最強論（要等角色頁）、條目頁、時間線、固有魔法表、首頁、辭典、查核、建置發布。

**專題工作流**：`tools/article_workflow.js`，`args: {"slugs": [...]}`，一篇一位寫手，輸出 `/home/user/work/content/articles/<slug>.json`（暫存小節在 `articles/_parts/`）。素材檔由 `python3 tools/art_material.py [slug…]` 產生到 `/home/user/work/plan/art_src/<slug>.md`（plan 條目＋topic 相符的全部設定筆記＋相關條目彙整路徑）。檢查用 `check_page.py <檔> --part`。

**撞到用量上限時**：失敗的代理不留檔案（偶爾寫完才失敗，重跑前先看檔案在不在）。重跑時重新產生 lanes（`char_lanes.py` 會自動跳過已完成的頁與分段；專題則只傳還沒有 JSON 的 slug），再開工作流。

`site-wiki` 分支上那份 HANDOFF.md 是舊版（停在 107/186），以本分支這份為準。

## 2.7 用量管理（必讀，11/19 的教訓）

使用者要把每週額度用完，但**不能白白浪費**。11/19 早上一次開 10 條工作流、20 個代理同時跑，16 分鐘就用完一個 5 小時窗口；撞上限那一刻約 20 個代理寫到一半，白花約 660 萬 tokens（約一個窗口的 35–42%、每週額度 5–8%）。之後那個窗口剩下的 4 個多小時完全閒置。

**規則**
1. **開跑前先算**：每小時消耗 × 小時數，對照窗口和每週剩餘額度。每週額度通常才是真正的限制（週五 22:59 台灣時間重置）。
2. **不要撞上限**：撞上限時正在跑的代理全部白花。同時人數要讓一個窗口用不到 100%。
3. **同時人數**：一條工作流同時最多 2 個代理（機器 4 核心）。實測（Opus 5.5、思考程度 high）：2 個代理 ≈ 每小時用掉窗口 30%；1 個 ≈ 15%（推算）。11/19 13:05 起改成一次 1 個代理（queue_workflow.js 逐項串行），預估週額度約週五白天用完。
4. **換算**（11/19 用使用者截圖校準）：窗口 1% ≈ 15.6 萬非快取 tokens，整個窗口約 1560–1860 萬；一個窗口約等於每週額度 13–18%（週用量只顯示整數，誤差大）。`python3 tools/usage_rate.py <起> <迄>`（UTC）量代理實際消耗。換模型或思考程度後要重新校準。
5. **我看不到使用者的額度百分比**：容器裡只有撞上限被拒絕時才記錄重置時間，平時沒有剩餘量。需要時請使用者截「使用量」頁面，用上面的方法對上。
6. **窗口從重置後第一次使用起算，不是整點**（例如 12:29 開始、17:29 重置）。檢查排程的分鐘要對準重置時間後一兩分鐘。
7. **續跑排程只會叫醒建立它的工作階段**。換工作階段後要自己重建排程（每小時一次，分鐘對準窗口），並刪掉舊的；全部做完後刪除。
8. **小角色合併寫**：一般角色用 `tools/batch_singles.py` 把素材少的 2–3 位併給一位寫手（130 位 → 87 位代理），省掉重讀規格的固定成本。
9. **寫手存檔續寫**：腳本已要求寫手每寫完一節就存暫存檔、開始前先找暫存檔接著寫，中斷時只損失重讀素材的部分。
9. **回報數字前先查記錄**：不要憑印象說「幾個代理、幾條工作流」（11/19 曾把 20 個說成 24 個）。進度用 `python3 tools/progress.py --list`。
10. 跟使用者說時間一律用台灣時間（UTC+8）；用使用者當下的繁簡字體回答。

## 2.8 目前停點與續跑方式（2026-11-20 16:00 台灣，最新，以這節為準）

**狀態**
- 主角群 32 位角色頁全部完成（`content/pages/`，32 份 JSON，check_page.py 都通過）。
- 專題：world 25/25、systems 24/28。**沒寫的 systems 4 篇**：`time-magic`、`time-travel-rules`、`law-of-cycles-ultimate-devil`、`variant-forms`（都沒有暫存小節；time-magic 只開始幾秒就停）。
- 還沒開始：一般角色 130 位（single）、變體 12 位（variant）、potential 8 篇（要等角色頁的「未現的可能」）、最強論、條目頁 622、時間線、固有魔法表、首頁、辭典、查核、建置發布（順序見 2.6 與 6.3）。
- 沒有任何排程、工作流或背景程序在跑（11/20 16:00 全部停掉）。使用者有兩個帳號，**哪個帳號說「繼續」就由那個帳號接手**；開工前用 `list_triggers` 確認自己帳號沒有殘留的魔紀排程。

**續跑步驟**
1. 照 RESUME.md 還原環境（data 分支 worktree 放 `/home/user/data-wt`，`git checkout -B data origin/data`）。`tools/` 整個複製到 `/home/user/tools/`，`work/pace.json`、`work/run_state.md` 也複製到 `/home/user/work/`。
2. 先問使用者這次要用到週額度剩多少（或給一張用量截圖），再決定預算。
3. 產生佇列：剩下的 4 篇 systems 用 `{"art":"slug"}`；之後一般角色 `python3 tools/batch_singles.py`（2–3 位小角色併給一位寫手），變體 `--mode variant`。把 `{"items":[...]}` 存成 `/home/user/work/queueN.json`。
4. 開佇列工作流：腳本 `tools/queue_workflow.js`，**一次只跑 1 個代理**。第一次把整份檔案內容當 Workflow 的 `script` 參數、`args` 帶 items；Workflow 回傳的 scriptPath 之後可重用（只在那個工作階段有效）。
5. 自動備份：`cd /home/user && nohup bash tools/autobackup.sh > /home/user/work/autobackup.out 2>&1 &`（每 10 分鐘把 content、tools、run_state.md、pace.json、queue*.json 推到 data 分支）。把腳本裡的 Claude-Session 網址換成自己的工作階段。工作者重啟後背景程序會消失，每小時檢查時要確認。
6. 控速：`tools/pace.py` 讀 `/home/user/work/pace.json`（`start`/`end` 為 UTC、`budget_M` 為允許的非快取 tokens 百萬數、`mode`：`asap` 連續跑到預算／否則按時間平均、`queue` 指向佇列檔），印 GO／WAIT／STOP／DONE。`tools/budget_watch.sh <journal.jsonl>` 在背景等到 STOP，再等下一個代理剛開始時結束，這時 TaskStop 佇列，寫到一半的代理不會白費。
7. 每小時檢查排程（`create_trigger`，名稱以「魔紀考據錄」開頭）：確認 autobackup、跑 pace.py、看佇列、在 run_state.md 記一行。全部做完或使用者要停時刪掉。

**用量校準（11/20，用使用者截圖校準）**
- 週額度 1% ≈ **134 萬**非快取 tokens（08:50–15:13 代理用 18.8M，週用量 47%→61%）。5 小時窗口 1% ≈ 18.4 萬，整窗 ≈ 1840 萬 ≈ 週 13.7%。兩個帳號的數字接近。
- 1 個代理（Opus 5.5、effort high）連續寫 ≈ 每小時 3.0M tokens ≈ **週 2.2%／窗口 16%**，一個窗口用不滿，不會撞 5 小時上限。
- 速度參考：1 個代理一小時約完成 3 項（專題一篇約 15–20 分鐘；主角群一位 3 個代理約 50–60 分鐘）。
- 11/21 實測（Opus 5.5、effort high）：一般角色單人約 0.38M、兩三位合寫一項 0.3–0.6M（15–25 分鐘）、變體 0.2–0.4M（5–10 分鐘）；10 條同時跑約 35 分鐘各寫 3 項。週額度 1% ≈ 134–150 萬、窗口 1% ≈ 18.8–19.5 萬。
- 每天至少請使用者給一張用量截圖校準；使用者自己也會用額度，週額度以截圖為準。
- **11/21 教訓（浪費約窗口 7%）**：12:14 用前一天的換算（窗口 1% ≈ 18.4 萬）以為窗口還剩很多，一次加開 6 個代理；12:15 使用者截圖顯示窗口已 71%（實際 1% ≈ 12.3 萬），只好把剛開 1 分多鐘的 5 個停掉，約 0.87M tokens 全白花（代理剛開始都在讀規格和素材，還沒存任何暫存檔）。規則：
  1. **加開代理前一定先請使用者給一張當下的用量截圖**，不要只靠 tokens 推算；換算每天、每個時段都可能差 1.5 倍。
  2. **開了就不要馬上停**：代理開頭幾分鐘的成本最高，而且沒有暫存檔可接續。寧可少開，讓它寫完。
  3. 要在期限前用完窗口時，保守開（例如先開到預估的 70%），看截圖再補。
  5. **不准自己停下執行中的代理或工作流，要先問使用者並得到同意**（使用者 11/21 規定）。容器裡用 .claude/settings.local.json 把 TaskStop 設成 ask。
  4. 回報時不要說「浪費很少、暫存檔會接著用」這種沒查過的話；先查 parts/ 和用量紀錄。

## 2.9 目前停點（2026-11-25 20:00 台灣，最新，以這節為準；2.8 以前是歷史紀錄）

**狀態：HANDOFF 6.3 的撰寫全部完成，6.4 查核完成第一輪，6.5 已發布預覽。**
- 角色頁 174、條目頁 622、專題 63（含最強論、potential 8 篇）、時間線 3156 條（8 個時代）、固有魔法表 174 列 12 類、辭典（條目自動收錄＋術語 131 條）、首頁（導讀、閱讀順序 12、冷知識 70）。
- 設定資料集（マギアアーカイブ 1–4 巻，`doppel-ref` 分支，vol1–4/pNNN.jpg）的魔女化身資料已補進 138 個角色頁（資訊欄「魔女化身」＋戰鬥小節「設定資料集中的魔女化身」）。出處標記格式 `{{src:設定資料集 N巻 pNNN|引文}}`，check_page.py 已支援。轉錄資料在 `work/plan/doppel_ref/`。沒資料的 36 頁是 Q 版、Scene0、聯動、後期角色等，設定集本來沒收。第 4 巻 p176–228 魔女圖鑑尚未轉錄（使用者沒下令）。
- 查核第一輪：86 頁（最強論、world/systems 專題 53、篇幅最大的主角群角色頁 32）。每頁 15–30 條回原文查證並直接修正，紀錄在 `work/verify/<id>.md`。合計 2379 條，約 25% 有問題（有誤、過度推論、出處不符），已全部修正。**沒查到的頁面（其他 142 個角色頁、622 條目頁、potential 8 篇、時間線）錯誤率應該差不多，建議再跑一輪**，腳本 `tools/verify_workflow.js`（args `{items:[{kind:"page"|"art", id}]}`）。
- 網站：`site-wiki` 分支 `site/content/` 已放入全部內容（11/25 提交）。建置 `cd site && MJK_CONTENT=<content> MJK_DIST=<dist> python3 build.py`，0 個未解析連結，dist 約 87MB（hant、hans 各 42MB）。本機測試要開 `dist/standalone.html`（`index.html` 是給 Artifact 包的片段）。
- 預覽（私人）：https://claude.ai/artifact/3NQhSg5MmCgvffjmtCYhAY 。超過單次 64MB 上限，要分兩次 publish 同一個 file_path：第一次帶 `data/hant/*`，第二次帶 `data/hans/*`。從別的工作階段更新要傳 `url` 並先 read。分享設定由使用者在 Share 選單操作。

**使用者決定（11/25 22:xx）**：角色頁內容詳細、讀來有趣，但有些用詞描述尷尬。使用者之後會抽空把每個大類各看 1–2 頁、指出全部問題，再照那個標準修改全站文字。**在使用者提出之前，不要改寫百科的文風或格式**（含資訊欄格式統一，這要等使用者的標準）。11/25 23:xx 使用者指示先做資訊欄格式統一，已完成：規則 work/FORMAT_SPEC.md，工具 tools/fmt_prep.py、fmt_workflow.js、fmt_check.py、fmt_apply.py；392 個欄位送審、259 個改寫（168 頁＋固有魔法表），網站已重發。正文小節的用詞文風仍等使用者的標準。

**改文風時保護事實的做法（使用者 11/26 確認要有；第二輪查核完成後才開始改文風）**
1. 基準：第二輪查核全部完成、重建發布後，在 data 分支打 tag `style-baseline`（之後所有比對都對這個版本）。
   - **已完成（11/26 23:2x 台灣）**：基準是 data 分支 commit `47e4a7b`（遠端拒絕推送 tag，回 403，所以只有本機 tag；新工作階段用 `git worktree add <dir> 47e4a7b` 或 `git show 47e4a7b:content/...` 取基準）。第二輪查核 311 項全部完成，site-wiki `18e1fbd`，預覽 v7/v8。
2. 改文風的規則：只改寫法不改意思；不刪出處標記、連結、人名、數字；盡量局部修改使用者指出的問題類型，不整篇重寫。`work/verify/<id>.md` 的查核紀錄（含判定「正確」與修改過的）一起交給改文風的代理，標明這些敘述已查證，只能換說法。
3. 程式比對：`python3 tools/style_guard.py <基準 content> <新 content>`，標出遺失的場景出處、連結、數字。
4. 意思比對：所有被改動的句子把舊句與新句並排，交給另一位代理判斷意思是否相同；不同的退回保留舊句。
5. 查核過的條目再回查一次（紀錄裡有場景編號，成本約第一次的十分之一）。
6. 每一版都在 git 歷史裡（data 分支每 10 分鐘自動備份），出錯可以拿舊版比對還原。

**11/26–27 查核續做（最新）**
- 小條目頁 472 頁全部查過（每頁 8–12 條，6 頁一代理，`tools/workflows/verify_small_workflow.js`）：6227 條，正確 81%、過度推論 8%、有誤 6%、出處不符 4%，已全部修正。紀錄 `work/verify/<頁id>.md`。
- 角色頁補查（只查第一次沒抽到的小節，`tools/workflows/verify_char3_workflow.js`，紀錄 `work/verify/<cid>-r3.md`）：128/174 頁、3342 條，正確 78%、過度推論 11%、有誤 7%、出處不符 4%。**還剩 46 頁沒補查**（清單 `work/queue_char3.json` 中沒有 -r3 紀錄的）。
- 時間線第三輪（`verify_tl3_workflow.js`、`work/queue_tl3.json`）與時間線閱讀改版（預設只顯示主線、依章收合、一句話標題、重點標記）：**使用者 11/27 指示暫時擱置**。
- 全站累計查證約 2.15 萬條；全站約 6.7 萬句有出處標記，約三成查過。
- 改文風基準更新為 data commit `11a102e`（site-wiki f425cd6，預覽 v9/v10）。
- 用量校準（11/27 截圖）：週 1%≈1.27M 代理非快取 tokens；5 小時窗口 100%≈17.4M。容器約每小時被回收，背景程式要重開。窗口的真實起點會漂移（11/27 是 23:40、04:39、09:40、14:40 UTC）。

**本輪的工具（都在 tools/）**：`tl_prep.py`（切時間線素材）、`timeline_workflow.js`、`tl_check.py`、`tl_merge.py`（合成 content/timeline.json）、`final_workflow.js`（magic、glossary、home）、`verify_workflow.js`、`budget_stop.sh <from UTC> <M>`、`window_guard.sh <S> <E> <M>`（到上限寫 STOP_QUEUE，工作流在項目之間停下）、`usage_rate.py`。工作流腳本要放在 repo 工作目錄裡（例如 `.claude/`，並加進 .git/info/exclude）Workflow 才讀得到。

**用量教訓（11/24–25）**
- 使用者會在本地用同一個帳號，代理用量推算的窗口與週額度會偏低。11/24 晚上代理只用了 7.9M 非快取就撞到 5 小時上限。**撞上限或數字對不上時，先請使用者截圖，不要自己重開。**
- 校準：週 1% ≈ 1.46M 非快取 tokens；窗口 1% ≈ 19 萬（只算代理）。1 個代理（Opus 5.5、effort high）每小時約 2.3–3.3M。
- 容器在沒有代理跑時大約每小時被回收，背景程式會消失；有代理在跑時要每小時確認並重開。
- 訂閱約 11/30 結束；週額度在週五 22:59（台灣）重置；使用者還有一張「完整重置」，額度用完時由使用者按。

**下一步（照順序，使用者沒另外指示時）**
1. 第二輪查核：其他角色頁（篇幅由大到小）、條目頁（組織、地點、事件等大條目優先）、potential、時間線抽查。
2. 每次查核後重建、重發預覽，提交 `site-wiki`。
3. 使用者要公開時，提醒他從 Share 選單設定。
4. 使用者提過本地有半成品「魔紀回憶站」（百合向，GPT 時代文字風格不一），百科完成後可能要結合：建議兩站分開、共用百科的關係與出處資料、先定文風再試寫。等使用者上傳到新分支再評估。

## 3. 倉庫結構

| 分支 | 內容 |
|---|---|
| `main` | 使用者上傳的 RAR 分卷，**不要動** |
| `site-wiki` | 網站：`site/src/`（index.html 模板、style.css、app.js）、`site/build.py`、`site/content/`（內容原稿） |
| `data` | 中間資料：`corpus/`、`notes/`、`tools/`、`work/`（規格、登錄表），以及 `RESUME.md`、本文件 |

推送注意：這個倉庫是淺層 clone，預設只追蹤 `main`。新分支推送後要加 fetch refspec，不然 git 會誤報「沒有遠端分支」：
```bash
git config --add remote.origin.fetch '+refs/heads/site-wiki:refs/remotes/origin/site-wiki'
git config --add remote.origin.fetch '+refs/heads/data:refs/remotes/origin/data'
git fetch origin site-wiki data
```
`data` 分支用 git worktree 放在 `/home/user/data-wt`（`git worktree add /home/user/data-wt origin/data`，再 `git checkout -B data origin/data`）。

---

## 4. 資料管線

```
main 的 RAR → unar 解壓（p7zip 16 不支援這個 RAR5，要用 unar）→ 內層 zip → Scenarios_full/*/…/*.json
  → tools/extract.py：抽出 textLeft/Right/Center、textAv*、narration、Fnarration、textSelect
       說話者名稱按左/中/右位置延續（JSON 只在換人時寫名字）
       [textRed:X] [textBlue:X] [textBlack:X] [textYellow:X] 要保留內文 X（早期版本誤刪過，已修正）
       其他 [chara:…] [se:…] [wait:…] 標籤刪除，@ 是換行
       同一說話者的連續台詞合併成一行
  → tools/dedupe.py：重播活動的重複場景（整段 hash 相同）改成「與 XX 相同，略」→ /home/user/corpus_dd（= data 分支的 corpus/）
  → tools/chunk.py：切成 186 塊 → /home/user/chunks/cNNN.txt（結果確定，id 穩定）
  → 閱讀代理人（work/READER_SPEC.md）→ /home/user/notes/cNNN.json
  → tools/aggregate.py keys → work/agg/keys.tsv
  → tools/automap.py → 角色名誤寫成 x: key 的自動對回 c id
  → 條目歸併代理人（work/SPEC_REGISTRY.md）→ keymap.json、entities_draft.json
  → tools/aggregate.py digest → /home/user/work/facts/<id>.md（每個條目一份事實彙整）+ units.json、timeline_raw.jsonl、mechanics_raw.jsonl、terms.tsv、apps.json
  → tools/stories.py → site/content/stories.json（617 個劇情單元的摘要索引）+ scene2story.json（場景編號→劇情頁）
  → 寫手代理人 → site/content/pages/*.json、articles/*.json、timeline.json、magic.json、glossary.json
  → site/build.py → site/dist/（hant + hans 兩套 JSON 資料分片 + index.html + standalone.html）
```

### 閱讀筆記格式（見 `work/READER_SPEC.md`）
每塊一份 JSON：`units`（單元摘要、劇中時間、正史性質、揭露的設定）、`entities`（每個實體的事實，含分類、出處場景編號、日文引文、可信度）、`relations`、`timeline`、`mechanics`（世界規則）、`feats`（戰力表現）、`potential`（未現型態的線索）、`terms`（術語譯名）。每塊約 300–500 條事實，186 塊合計約 6.3 萬條。
- 角色 key：`c` + 角色 id（`c1001`）。換裝變體歸本體；特殊型態（謠鶴乃、聖阿莉娜、究極小圓等）用自己的 id。
- 其他實體 key：`x:` + 日文正式名。

### 角色登錄（`work/char_registry.json`）
每筆：`id, page, base, name, jp, aliases, group, team, color, order`。分組 id：`mikazuki`、`magius`、`kamihama`、`futagi`、`tokime`、`othercity`、`mitakihara`、`spinoff`、`historia`、`special`、`scene0`、`collab`。重點判斷：
- 二木市勢力是「Promised Blood（プロミストブラッド）」，原文沒有「Prominence」。
- 新瑪吉斯（藍家姬奈為首）歸 `magius`。
- 湯國市四人依她們潛入的勢力分組。
- Puella Care（莉薇婭、月出里、夜鶴）歸 `othercity`。
- 愛生眩改歸 `scene0`。
- 注意：閱讀員把 Scene0 ver.、眼鏡焰等變體的事實多半記在**本體 id** 下。寫這些變體頁時，要從本體的事實彙整裡挑出對應來源（Scene0 的場景編號是 90xxxx），並 grep 原文補足。

---

## 5. 網站設計（`site-wiki` 分支）

- **純前端、無框架**：vanilla JS 單頁應用。hash 路由只用 `#名稱` 形式，因為要能在 claude.ai Artifact 裡跑，只允許 `#` 加上 ASCII 字母、數字和連字號。
  - `#c1001`：角色頁；`#c1001-wish`：角色頁某一節
  - `#e-<slug>`：設定條目；`#a-<slug>`：專題文章；`#s-<storyid>`：劇情頁；`#era-<id>`：時間線時代；`#q-<詞>`：全文搜尋
  - `#chars`、`#timeline`、`#world`、`#systems`、`#magic`、`#power`、`#potential`、`#stories`、`#glossary`、`#graph`、`#about`、`#more`
- **「方便操作」的設計**：
  - 搜尋面板：`/` 或 Ctrl/⌘K 開啟，可搜中文名、日文名（片假名和平假名互通）、別名；Tab 切換到全文搜尋。
  - 連結懸停預覽卡（桌面）。
  - 出處標記 ※ 點開會顯示劇情單元、場景和日文原文，並可跳到劇情頁。
  - 角色頁：右側資訊欄與目錄跟著捲動並標示目前段落；手機改成頂部小節標籤列。另有關係卡片和關係網小圖、出場劇情清單、「在其他條目中被提及」反向連結、同組上一位／下一位。
  - 時間線：可依事件性質篩選、依角色或關鍵字過濾、時代跳轉。
  - 固有魔法：表格與手機卡片兩種版面，可分類篩選。
  - 全站關係圖：canvas 力導向，可拖曳、縮放、聚焦。
  - **簡繁切換**：資料在建置時用 OpenCC t2s 預先轉好兩套，切換不重新載入，並保留閱讀位置；日文欄位、日文引文不轉換。
  - 返回上一頁時還原捲動位置；記住篩選和最近瀏覽；深淺色主題；手機底部分頁列。
- **內容原稿格式**：Markdown，加兩種擴充語法：
  - `[[c1002]]`、`[[c1002|八千代]]`、`[[x:ドッペル|魔女化身]]`：內部連結，建置時解析名稱、別名和 key。
  - `{{src:單元 場景編號|日文引文}}`：出處標記，建置時從 6 位場景編號對到劇情頁。
- 視覺：淡紫灰紙色加玫瑰洋紅強調色；標題用霞鶩文楷 TC，內文用 Noto Serif TC/SC，介面字用 Noto Sans。角色頁的主題色就是她的靈魂寶石色，並用寶石形狀當圖示。
- 測試：`tools/shoot.js` 用 Playwright 截圖桌面和手機版（`node shoot.js http://localhost:8765/standalone.html 輸出目錄 路由…`）。用 `MJK_CONTENT=… MJK_DIST=… python3 site/build.py` 指定內容和輸出目錄。
- 發布計畫：用 Artifact 工具發布多檔案頁面（`dist/index.html` 加 `data/hant/*.json`、`data/hans/*.json`，路徑相對）。網站要清楚標示「非官方粉絲考據」，不能冒充官方。`dist/standalone.html` 可用於 GitHub Pages 等其他主機。

---

## 6. 接下來要做的事（依序）

### 6.1 補完閱讀筆記（✅ 已完成；以下留作日後重跑或定向補讀的參考）
照使用者指定的數量，從 `RESUME.md` 缺塊清單最前面開始。用 `tools/read_lane_workflow.js` 這個 Workflow 腳本，`args: {"chunks": [...]}`。**每條工作流同時只跑 2 個代理**（機器 4 核心，上限是 CPU 數減 2），所以要平行多開幾條，例如 20 塊就開 10 條、每條 2 塊。每塊約 12–20 分鐘。
- 介面顯示「已停滯」通常是誤報：代理人讀完原文後，要花好幾分鐘一次寫出約 15 萬字元的筆記，這段期間沒有任何紀錄。
- 要取消排隊中的代理、但讓正在跑的做完：把 `work/READER_SPEC.md` 換成「取消通知」（剛開始、還沒讀分塊的直接回 CANCELLED；已在寫筆記的照完整規格做完）。事後務必換回完整規格。
- 跑完先用 `python3 tools/check_notes.py` 確認（會列出缺的、JSON 不合法的，以及事實數或檔案大小過少的「薄筆記」），再推到 `data` 分支（或開 `tools/autobackup.sh`，每 10 分鐘自動推一次）。

### 6.2 條目歸併（✅ 已完成；以下是實際做法，重做時照這個）
實際流程（工具都在 `tools/`）：
1. `aggregate.py keys` → `reg_prep.py`：依種類與預分群把 x: key 分 15 批（`work/agg/reg/bNN.tsv`，b01 因內容過濾拆成 b01a/b01b）。
2. 每批一位歸併代理寫 `reg/bNN.json`，再一位查核代理修正（備份 `bNN.pre-verify.json`）。查證工具 `keyfacts.py`（依 key 印事實）。
3. `reg_merge.py check` → `recon_prep.py`：產生 6 個種類組清單 `reg/fam_*.tsv` 與總索引 `reg/all_index.tsv`；每組一位跨批合併代理寫 `reg/recon_*.json`，再一位懷疑者推翻誤併。查證工具 `entfacts.py`（依條目 uid 印事實）。
4. `reg_merge.py final` → `work/agg/keymap.json`、`entities_draft.json`；`build_entities.py` → `content/entities.json`（暫存在 `/home/user/work/content/`，備份在本分支 `content/`）。
5. `stories.py`（`MJK_CONTENT=/home/user/work/content`）→ `aggregate.py digest` → 再跑一次 `stories.py`。stories.py 已改成依「類別＋單元編號」對摘要（616/617）。
注意：代理在回覆或指令裡大段抄錄劇本原文時會被內容過濾擋下，提示詞要寫明不要抄錄原文。

以下是原本的計畫說明：
1. `python3 tools/aggregate.py keys`、`python3 tools/automap.py`
2. 依 `work/SPEC_REGISTRY.md`，把 `keys.tsv` 裡的 x: key 按種類或頻率分批（每批約 500 個）交給歸併代理人，合併成 `work/agg/keymap.json`（原始 key → 標準 id）和 `work/agg/entities_draft.json`。
3. 把 `char_registry.json`（角色）和非角色條目合成 `site/content/entities.json`：每筆 `id, kind, group, name, jp, aliases, short, color, order, keys`。`kind` 用 `character`、`npc`、`witch`、`familiar`、`uwasa`、`doppel`、`organization`、`place`、`concept`、`ability`、`item`、`event`、`term`。page:false 的變體 id（如 c1101）放進本體的 `keys`，讓連結能解析到本體。
4. `python3 tools/aggregate.py digest`，產生每個條目的事實彙整與 `apps.json`（出場劇情）。
5. `python3 tools/stories.py`（環境變數 `MJK_CONTENT=site/content`），產生劇情索引。

### 6.3 撰寫（用 Workflow 平行跑，ultracode）
- **角色頁**：174 頁，規格 `work/SPEC_CHAR.md`。一頁一位寫手：讀該角色的事實彙整，再**親自讀她的角色劇情**並 grep 回查，寫出 `site/content/pages/c####.json`。主角群的事實彙整可能非常大（環彩羽光前 25 塊就有 550 條事實），超過一個代理吃得下的量時，就分段落交給多位寫手，或先分來源各做一份濃縮再合併。寫完把 `apps.json` 裡的出場劇情填進頁面的 `apps` 欄位。
- **設定條目頁**：facts 加 refs 大於等於 8，或設定上很重要的非角色條目，規格 `work/SPEC_ENTITY.md`。
- **專題文章**：先派一位「規劃代理」讀 `mechanics_raw.jsonl` 的主題分佈和各單元揭露的設定，提出文章清單；再一篇一位寫手，規格 `work/SPEC_ARTICLE.md`。預想的清單：
  - 世界觀（cat=`world`）：神濱市與地理、神濱為什麼能「拯救魔法少女」、瑪吉斯之翼、謠與都市傳說、時女一族、二木市與 Promised Blood、新瑪吉斯與第二部各勢力、湯國市等其他城市、歷史上的魔法少女（Puella Historia）、Scene0 的世界、鏡界、丘比在魔法紀錄中的角色。
  - 能力體系（cat=`systems`）：願望與固有魔法的規律、魔女化身、自動淨化系統、謠的製造與規則、調整、連結與 Magia、魔女・使魔・結界（簡述）、時女一族的術、鏡界與鏡像、心魔（キモチ）、特殊變種（謠化、聖、究極、∞、惡魔、魔女化身化、Eve 等）、記憶與魔力的傳承。
- **時間線**：一個時代一位寫手，規格 `work/SPEC_TIMELINE.md`，素材是 `timeline_raw.jsonl` 依 era 篩選的事件和 `units.json`。時代暫定：`ancient`、`history`、`pre_story`、`part1`、`part2`、`ph`、`scene0`、`other_world`、`event`。`part1` 和 `part2` 事件量很大，可再依章節切開。最後合成 `site/content/timeline.json`（`{intro, eras:[{id,t,r,md}], ev:[{e,w,md,c,src,who}]}`）。
- **固有魔法表** `site/content/magic.json`：從角色頁的 info 欄取出願望與固有魔法，再派一位代理分類（`cats`：例如治癒・修復、精神・記憶、時間・因果、空間・結界、強化・變化、操縱・召喚、感知・預知、創造・幻象…）。
- **最強論**：角色頁寫完後才做，規格 `work/SPEC_POWER.md`。先讓 3 位分析者各自獨立分析（維度各有側重），再派一位綜合者整合。素材是各角色頁的 power、magic、battle、potential 小節，加上 feats 彙整檔（從各 digest 抽出「戰力表現」段落合成 `work/agg/feats.md`）。
- **未現之形**（cat=`potential`）：彙整各角色頁「未現的可能」和筆記的 `potential`，按類型寫專題：可能的魔女形態、魔女化身的進化、魔法的極限用法、組合技、覺醒條件。全部明確標示為推測。
- **首頁**：`site/content/home.json` 補上 `intro`（《時間簡史》式導讀）、`path`（建議閱讀順序 `[[href, 標題, 說明]]`），以及 `facts`（從筆記裡挑 40–80 條冷知識，附連結）。
- **辭典** `site/content/glossary.json`：用 `terms.tsv` 加上 page:false 的條目。

### 6.4 查核
重要頁面（主角群約 40 位、全部專題、最強論）另派查核代理：每頁挑 10–20 條關鍵敘述 grep 原文驗證，回報錯誤後修正。可以用多位查核者，各從不同角度找錯（事實、時間、譯名一致性、推測有沒有標示）。

### 6.5 建置與發布
1. `python3 site/build.py`，檢查 `site/unresolved.json`（解析不了的連結）。
2. 用 Playwright 截圖檢查桌面與手機版、深淺色、簡繁切換。
3. 用 Artifact 工具發布 `site/dist/`（多檔案：`files` 對應 `data/hant/*.json` 和 `data/hans/*.json`），`icon` 用 `book`。
4. 提交 `site-wiki`，`site/content/` 也一併備份到 `data` 分支。

### 6.6 之後（使用者有興趣、還沒下令）
- 百合線與角色羈絆分區：統計、定向補讀、每對 CP 一頁，前端加「選兩位角色看所有同場劇情和關係時間線」的工具。
- 其他主題併入同一輪定向補讀。

---

## 7. 踩過的坑

- **RAR5**：p7zip 16.02 解不開，用 `unar`。內層是 zip，也用 unar 解（`apt-get install -y unar`）。
- **劇本標籤**：`[textRed:電波少女]` 這類標籤的內文是劇本重點詞，一定要保留。
- **用量上限**：Workflow 失敗訊息是「You've hit your 5-hour limit」時，代表帳號用量到頂，要等重置時間過了才能再跑。失敗的分塊不會產出檔案，重跑即可。
- **工作者程序重啟**之後，背景的 `nohup` 程序會消失（例如自動備份），要重新啟動。
- **Artifact 限制**：hash 只能用 `#名稱`；外部腳本只能從 cdnjs 等白名單載入（目前完全沒用外部腳本）；字型只能用 Google Fonts；`fetch` 只能讀同一個 artifact 的相對路徑檔案。
- 寫手引用原文時，日文引文要**原封不動**照抄（建置時不轉簡體），方便日後 grep 查核。
