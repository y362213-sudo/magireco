# 補跑閱讀筆記：執行狀態（本工作階段 session_0162q2rLTSB5tfqukFKvq97K）
- 做法：每批 10 塊（5 條 magireco-read-lane 工作流 × 每條 2 塊），一批全部結束 → check_notes.py → 推 data → 下一批。
- 工作流腳本：/root/.claude/projects/-home-user-magireco/2370949f-695e-5901-91e6-0c4984e679db/workflows/scripts/magireco-read-lane-wf_3f762b86-65c.js（= tools/read_lane_workflow.js）
- 排程（台北時間，一次性，全部跑完後刪除剩下的）：
  trig_01Mn23nciVxYjtSMSMvr69Wt 11/06 02:11
  trig_01MP9KWWP6AyvHDe9qaPWv2v 11/06 07:11
  trig_01PrmZfdELQeG3Z9gqUzrYFz 11/06 12:11
  trig_01W8pjxaJXZFXEeGMigxRRHP 11/06 17:11
  trig_01Cw68kNqKW7JqQ34LWJx5L2 11/06 22:11
  trig_019MF6p5mdUo1EBWFQsmiMNc 11/07 03:11
  trig_01FYrrgvD7A3jAdm7gYxiQEM 11/07 08:11
  trig_01UGUs7au2DcYZhyoAcfwY6u 11/07 13:11
## 批次紀錄
- 批 1（11/06 01:05 開跑）：c107–c116
  完成 11/06 01:26，117/186
- 批 2（11/06 01:26 開跑）：c117–c126
  完成 11/06 01:44，127/186
- 批 3（11/06 01:44 開跑）：c127–c136
  完成 11/06 02:05，137/186
- 批 4（11/06 02:05 開跑）：c137–c146
  02:08 撞到 5 小時上限（02:10 重置）。c138/c139/c141 存活；c137 c140 c142–c146 失敗，02:12 重跑（02:11 排程已觸發）
  完成 11/06 02:30，147/186
- 批 5（11/06 02:30 開跑）：c147–c156
  完成 11/06 02:49，157/186
- 批 6（11/06 02:49 開跑）：c157–c166
  完成 11/06 03:10，167/186
- 批 7（11/06 03:10 開跑）：c167–c176
  約 03:30 撞到 5 小時上限（07:10 重置）；c167、c172 其實已寫完（驗證單元齊全），只有 c173 沒產出。工作者程序重啟，autobackup 已重新啟動。
- 批 8（最後一批，11/06 07:13 開跑）：c173 c177–c185

# 撰寫階段（11/06 起）
- 角色頁工作流腳本：/root/.claude/projects/-home-user-magireco/2370949f-695e-5901-91e6-0c4984e679db/workflows/scripts/magireco-char-pages-wf_6a13d313-837.js
- 參數：python3 /home/user/tools/char_lanes.py <條數> --mode multi|single|variant
- 18:45 開 6 條主角群工作流（32 位，multi 模式）
- 續跑排程（台北時間）：
  trig_012cFshHHgWeJLT2qMDEE1km 11/06 22:21
  trig_011WZsGr7ftVXPQLsgLru9PY 11/07 03:21
  trig_01DrW665XwoPa1RrnGGsQrVZ 11/07 08:21
  trig_01JiP17YKTEehysvyhhs7zHS 11/07 13:21
  trig_019KUACmJ8Xk2bpPHpYTkNpD 11/07 18:21
  trig_01M3ScSVs3yYjf7SLEsPaLYd 11/07 23:21
- 11/06 19:20 撞上限（22:20 重置）；已完成 12 份分段。22:24 重開 6 條主角群工作流（已完成分段跳過）。check_page 加入兩岸通用字白名單。
- 11/07 ~03:00 撞上限（03:20 重置）；已完成 38 份分段，6 位分段齊全待編輯。03:23 重開 6 條。

# 第二輪撰寫（工作階段 session_0162q2rP4GzG7eJL9Ma7V6PZ，2026-11-18 起，Opus 5.5 / effort high）
- 工作流啟動器（Workflow 工具產生的路徑）：/root/.claude/projects/-home-user-magireco/5201b1d8-ee9a-5182-a8a3-89d8d1ed977f/workflows/scripts/magireco-lane-wf_cd347fdc-547.js
  args: {"script": "/home/user/magireco/.wf/char_pages_workflow.js" 或 ".../article_workflow.js", "args": <lane args>}
  （workflow() 只認工作目錄內的檔案，所以腳本複製到 /home/user/magireco/.wf/，已加進 .git/info/exclude）
- 11/19 00:00 UTC 開跑：6 條角色線（char_lanes.py 6 --mode multi，26 位）＋ 4 條專題線（world+systems 53 篇，一條 13–14 篇）
- 續跑：角色重新跑 char_lanes.py（自動跳過完成的）；專題只傳 content/articles/ 裡還沒有 JSON 的 slug
- 續跑提醒：send_later 約每 5 小時一次
- send_later：trig_01WUrGKsgebXQFAAhz5axttp（11/19 05:09 UTC）、trig_01514XnGnDdiLF32yhYUNZZg（11/19 10:09 UTC）；每次檢查時再排下一次

## 11/19 00:16 UTC 撞上限（12 條工作流、約 24 個代理同時跑，16 分鐘用完一個窗口）
- 完成：角色頁 c1006 c1007 c1021 c2002（共 10/32 主角群）；專題 8 篇（start-here story-map kamihama-city why-kamihama-saves magical-girl-basics senses-and-telepathy transformation-and-mana wishes-and-contracts）
- 使用者要求：額度恢復後**平均分配，一個窗口約用 4 小時**。所以改成**只開一條佇列工作流**（每條工作流同時最多 2 個代理）。
- 11/19 04:35 UTC 開跑佇列：tools/queue_workflow.js（= .wf/queue_workflow.js），args {"items":[角色 compact 物件 或 {"art":"slug"}]}，67 項：先收尾 8 位快完成的主角，再角色與專題交錯。
- **檢查時：佇列工作流還在跑就不要再開新的工作流**，只回報進度（python3 /home/user/tools/progress.py --list）。佇列因上限失敗時，等重置後用同樣方式重建佇列（只放未完成的）再開一條。
- 11/19 04:33 UTC：刪掉兩個 send_later，改成每小時 :05 檢查的排程 trig_01GFGE2bECbqC12mr35Ucydj（額度整點重置，最多晚 5 分鐘接上）。全部做完後要刪掉這個排程。
- 使用者偏好：說時間一律用台灣時間（UTC+8）。每週額度週五 23:00（台灣）重置。
- 11/19 12:35（台灣）使用者截圖：週用量已用 43%（剩 57%），目前窗口 12:29 開始、17:29 重置（窗口從重置後第一次使用起算，不是整點）。工作一直不停時窗口會接在 :29 → 檢查排程改成每小時 :31（trig_01GFGE2bECbqC12mr35Ucydj）。目標速度：一個窗口每小時約用 25%。
- 11/19 13:00（台灣）：寫手提示加上「每寫完一節就存檔、開始前先找暫存檔續寫」，中斷時不必從頭重來（目前這條佇列用的是舊提示，下一條佇列起生效）。目前佇列速度約 550 萬 tokens/小時（不含快取讀取）。
- 校準（11/19 12:59 台灣）：目前窗口 15% ≈ 234 萬非快取 tokens（12:35 時 4% ≈ 65 萬），所以窗口 1% ≈ 15.6 萬 tokens，整個窗口 ≈ 1560 萬（早上那輪 1860 萬才撞上限，所以實際約 1560–1860 萬）。週用量 43%→45% 對應窗口 4%→15%，粗估一個窗口 ≈ 週額度 13–18%。佇列 2 個代理同時跑 ≈ 每小時 30% 窗口。
- 11/19 13:05（台灣）：改成一次只跑 1 個代理（queue_workflow.js 逐項串行）。舊佇列在 wings-of-magius 剛寫完時停掉；witches-and-familiars 被中斷約 3 分鐘，排在新佇列第一個、會接續暫存檔。新佇列 63 項。預估每小時約用窗口 15%，不會撞 5 小時上限；週額度約週五白天用完。已在 main、data、site-wiki 與工作分支加 CLAUDE.md，新工作階段會自動被指到 HANDOFF.md。
- 11/19 13:10（台灣）：使用者今晚要自己用額度。暫停時段 11/19 16:20 – 11/20 02:30（台灣）。16:20 後在代理交接時停掉佇列（pause_watch.sh 背景等待 → TaskStop），02:31 的檢查重建佇列續跑。若使用者另有指示以使用者為準。
- 11/19 13:25（台灣）：小角色合併寫：主角群完成後，一般角色改用 python3 /home/user/tools/batch_singles.py 產生佇列 items（素材 <60KB 的 2–3 位併給一位寫手，130 位 → 87 位代理），變體用 --mode variant。queue_workflow.js 支援 {"batch":[...]}。
- 11/19 13:31（台灣）檢查：佇列在跑（1 個代理），完成 witches-and-familiars，正在 edit:c1015。估計本窗口用量約 23%，12:59 後速度約每小時 16%，16:20 停時約 70%。
