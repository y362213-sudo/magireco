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
- 11/19 14:31（台灣）檢查：佇列在跑（1 個代理）。新完成角色頁 c1015、c1008（共 12 頁），正在 life:c1004。本窗口估計約 45%，最近一小時約 21%（比預估 15% 快，角色頁比專題耗）。16:20 停時約 80–85%，不會撞上限。
- 11/19 14:48（台灣）使用者截圖：窗口 45%（重置 17:30）、週 49%。tokens 推算當時約 53%，所以校準改為窗口 1% ≈ 18.4 萬 tokens（整窗 ≈ 1840 萬）。週 45%→49% 對應窗口 15%→45%：一個窗口 ≈ 週 13%。更正：14:31 回報主角群 12/32 是錯的，實際當時 16/32；14:44 c1004 完成後 17/32（剩 15 位，藍家姬奈分段齊、只差編輯）。本窗口（12:29 起）完成 7 頁角色 + 5 篇專題。
- 11/19 15:06（台灣）：暫停監看 bm15krp6i 到背景 2 小時上限被停；重開為 b0atgakuc（08:20–09:04 UTC，即 16:20–17:04 台灣）。若 17:04 前沒等到交接，16:31 的檢查或監看結束時直接停佇列 wa1u06vg6。
- 11/19 15:18（台灣）使用者截圖 15:16：窗口 52%（17:29 重置）、週 50%。使用者指示：17:29 前用到約 99%，然後等當下代理寫完就停、保存進度。暫停時段改為 17:29 – 11/20 02:30。1 條佇列約每小時 16%，到 17:29 只到約 87%，所以加開第二條單篇工作流 wtlk7qgfg（run wf_ee354f31-1d5，只寫 curios-and-curses，取自佇列尾端，不會撞到主佇列），預估多用約 10%。停掉 16:20 監看 b0atgakuc；16:31 的檢查改開 pause_watch.sh 09:29 10:29（排程提示已更新）。
- 11/19 15:29（台灣）：第二條 curios-and-curses 完成（11 分鐘，2.3 萬字，檢查通過）。15:16–15:29 用約 126 萬 tokens ≈ 窗口 7%，估計現在約 59%。1 條佇列每小時約 16% → 17:29 約 91%。16:31 檢查時用 usage_rate.py（1%≈18.4萬）重算：預估 17:29 低於 92% 就再開一條單篇（emotion-energy-and-entropy，約 7%），高於就不開。
- 11/19 15:31（台灣）檢查：備份正常，佇列 1 個代理在跑，暫停計畫照 15:18 那筆。
- 11/19 16:16（台灣）使用者截圖 16:14：窗口 72%、週 52%。校準：07:16–08:14 UTC 384 萬 tokens = 20%，所以窗口 1% ≈ 19–20 萬 tokens。單條佇列約每小時 13.5%，17:29 約 89%，所以開第二條單篇 wxt5ov7u0（run wf_0b7ce0e2-7d0，emotion-energy-and-entropy，約 6.5%），預估 17:29 約 95%。已提前開暫停監看 bh6qrekuw（pause_watch.sh 09:29 10:14），結束時 TaskStop 佇列 wa1u06vg6；16:31 的檢查不用再開監看。
- 11/19 16:27（台灣）：emotion-energy-and-entropy 完成（1.8 萬字）。
- 11/19 16:28（台灣）：估計窗口約 77%，單條到 17:29 約 91%，再開一條單篇 w6knj6opj（run wf_43280678-2b5，other-magic-systems，約 5%），目標約 96%。寫手每節存檔，萬一撞上限明天可接續。
- 11/19 16:40（台灣）使用者要求：專題 curios-and-curses 標題改為「奇物與詛咒誌」（計畫檔、文章 JSON、引用它的其他文章都已改）。
- 11/19 16:31（台灣）檢查：備份正常，暫停監看 bh6qrekuw 已在跑（16:16 開），佇列 1 條 + 單篇 other-magic-systems。
- 11/19 16:37（台灣）：other-magic-systems 完成（1.6 萬字）。
- 11/19 16:36（台灣）：估計約 82%，單條到 17:29 約 94%；再開最後一條單篇 wawnp0l5m（run wf_01b9455f-ccf，mirror-copies，約 3–4%），之後不再加。
- 11/19 16:51（台灣）：mirror-copies 完成（2.1 萬字）。
- 11/19 17:06（台灣）使用者截圖 17:05：窗口 96%（比推算的高，tokens 推算約 92%）。改成提前停：監看改為現在開始（pause_watch.sh 09:06 10:00），doppel 專題（16:57 開始，21 節已存檔、快寫完）寫完就停佇列 wa1u06vg6。
- 11/19 17:09（台灣）：doppel 完成（17:07），下一個 core:c1033 剛開始，手動 TaskStop 佇列 wa1u06vg6（監看還沒反應就一起停掉）。本窗口（12:29–17:29）完成角色頁 11 頁（c1015 c2005 c1014 c1025 c1010 c1008 c1004 c1028 c2001 c2006 c1024）、專題 13 篇（innate-magic-rules kyubey causality-and-aptitude wings-of-magius witches-and-familiars curios-and-curses uwasa-legends emotion-energy-and-entropy other-magic-systems witchification mirror-copies kamihama-east-west doppel）。總計角色頁 21、專題 JSON 22（含 about）。暫停到 11/20 02:30。
- 11/19 17:31（台灣）檢查：佇列 17:09 已停，沒有工作流在跑，autobackup 因工作者重啟停了，已重開。暫停中，02:31 重建佇列。
- 11/19 18:31（台灣）暫停中檢查：autobackup 又因工作者重啟停了，已重開。
- 11/19 19:31（台灣）暫停中檢查：autobackup 確認。
- 11/19 20:31（台灣）暫停中檢查：autobackup 確認。
- 11/19 21:31（台灣）暫停中檢查：autobackup 確認。
- 11/19 22:32（台灣）暫停中檢查：autobackup 確認。
- 11/19 23:31（台灣）暫停中檢查：autobackup 確認。
- 11/20 00:31（台灣）暫停中檢查：autobackup 確認。
- 11/20 01:32（台灣）暫停中檢查：autobackup 確認。
- 11/20 02:33（台灣）：暫停結束，重建佇列 queue3（43 項：主角群 11 位 multi + world/systems 專題 32 篇，交錯排；c1033 有 core 暫存會接續）。開一條 1 個代理：task w3rb6pbbk，run wf_b81d08bf-75d，journal /root/.claude/projects/-home-user-magireco/5201b1d8-ee9a-5182-a8a3-89d8d1ed977f/subagents/workflows/wf_b81d08bf-75d/journal.jsonl。新窗口從這次開始（約 07:33 重置）。週額度剩多少未知，請使用者早上給截圖再決定要不要補單篇。
- 11/20 03:31（台灣）檢查：第一小時完成 c1033 冰室拉比（主角群 22/32）+ 專題 magia-union、auto-purification、survival-economy（專題 JSON 25），正在 core:c1009。用量約 313 萬 tokens ≈ 窗口 16%/小時（校準後）。排程提示已更新（去掉暫停時段）。
- 11/20 04:31（台灣）檢查：新完成 c1009 水波玲奈（主角群 23/32）、專題 adjustment、secrecy-and-society（專題 JSON 27），正在 uwasa-rules。本窗口（02:33 起）約 594 萬 tokens ≈ 30%，每小時約 15%，07:33 重置時約 75%；06:31 檢查時評估要不要補單篇。
- 11/20 05:31（台灣）檢查：新完成 c2004 美樹沙耶香（主角群 24/32）、專題 uwasa-rules、part2-factions、uwasa-fusion-and-holy（專題 JSON 30），正在 futatsugi-promised-blood。本窗口約 902 萬 tokens ≈ 46%，07:33 約 77%。
- 11/20 06:32（台灣）檢查：新完成 c1012 御園花凜（主角群 25/32）、專題 futatsugi-promised-blood、connect-and-magia、tokime-clan（專題 JSON 33），正在 witch-breeding-and-control。本窗口約 1214 萬 tokens ≈ 62–66%，07:33 單條約 80%。補一條單篇 wii40eijz（run wf_a5db92a9-7fe：between-girl-and-witch → dream-and-story-worlds，各約 5%），目標約 90%。**注意**：這兩篇也在主佇列 w3rb6pbbk 尾端；主佇列跑到它們之前（還有 30 多項）要在交接時停掉、用未完成項目重建，避免重寫。
- 11/20 06:47（台灣）使用者截圖 06:46：窗口 84%（08:29 重置）、週 89%。使用者要求今晚留 13% 週額度 → 已超過，立即停掉主佇列 w3rb6pbbk（停在 story1:c1011，c1011 core 已完成）與補充線 wii40eijz（between-girl-and-witch 已完成，dream-and-story-worlds 寫到一半、暫存在 _parts）。目前角色頁 25、專題 JSON 35。暫停到 11/21 02:30，排程已更新。教訓：週額度比推算消耗快（使用者自己晚上也用），每天至少要一張截圖校準週額度。
- 11/20 08:41（台灣）**交接給另一個帳號**：使用者指示改由另一個帳號的工作階段接續。本工作階段已刪除每小時排程 trig_01GFGE2bECbqC12mr35Ucydj、停掉 autobackup，不再跑任何工作流。最後狀態：主角群角色頁 25/32（c1011 秋野楓分段寫到一半，在 content/parts/）、world 15/25、systems 19/28、potential 0/8、一般角色 0/130、變體 0/12；「dream-and-story-worlds」有 4 份小節暫存在 content/articles/_parts/。between-girl-and-witch 已完成（在主佇列尾端，重建佇列時記得只放沒有 JSON 的）。
  教訓（新帳號也適用）：週額度比用 tokens 推算的消耗快，使用者自己也會用；每天至少要一張用量截圖，按「週額度」而不只是 5 小時窗口控速；新的一週開跑前先問使用者要留多少週額度給自己。

# 第三輪撰寫（另一個帳號，工作階段 session_016TELh9vfry77r18XwpXV3D，2026-11-20 起）
- 11/20 08:54（台灣）：接手。照 RESUME 還原環境（data-wt 在 /home/user/data-wt）。開佇列 queue4（26 項：dream-and-story-worlds 先接續暫存、主角群 7 位 multi、world/systems 專題 19 篇交錯），一次 1 個代理：task wcobztxyx，run wf_b7f4fe9f-c1d，args 在 /home/user/work/queue4.json。autobackup 已開（腳本改成也同步 work/run_state.md）。每小時檢查排程 trig_018W2Rx5uxHAjFJkuZRpTiaf（每小時 :54）。這個帳號的週額度與窗口還沒校準：已請使用者給用量截圖、說要留多少週額度。
- 11/20 08:55（台灣）使用者指示：均勻分攤額度，11/21 08:00（台灣）時週額度要剩 39%。還在等用量截圖（目前週用量、週重置時間）來算速度。
- 11/20 08:55（台灣）使用者截圖：窗口 2%（12:29 重置）、週 47%（週六 20:59 重置）。目標 11/21 08:00 剩 39% → 可用約 14% 週額度、約 23 小時、平均每小時約 0.6%。改成控速：tools/pace.py + work/pace.json（budget_M=18，即約 12% 週額度，留餘裕；換算沿用另一帳號的 1% 週 ≈ 150 萬非快取 tokens，待截圖校準）。現在的佇列 wcobztxyx 寫完 dream-and-story-worlds 就停（背景監看 ban9frkin → TaskStop）。之後每小時 :54 檢查：沒有工作流在跑且 pace.py 印 GO 才開下一項（一次一項、1 個代理）。
- 11/20 09:00（台灣）使用者改口：也可以按 1 個代理的速度提早用到週額度剩 39%。取消監看 ban9frkin，佇列 wcobztxyx 繼續連續跑。pace.json 改 mode=asap、budget_M=19.5（≈13% 週額度，可用 14%，留 1% 餘裕；1% 週 ≈ 150 萬 tokens 待校準）。pace.py 印 STOP 時（用量 ≥ budget−1.5M）：開 pause_watch.sh 在下一次代理交接時 TaskStop 佇列。1 個代理約每小時 2% 週額度 → 預估約 15–16 點到 39%。
- 11/20 09:55（台灣）檢查：used 3.4M / budget 19.5M (allowed now 19.5M, 5% of period); remaining items 22。08:51 起完成 dream-and-story-worlds、c1011 秋野楓（主角群 26/32）、yukuni-folklore、other-cities（world 18/25），正在 story1:c1020。佇列繼續跑，autobackup 正常。
- 11/20 10:55（台灣）檢查：used 6.2M / budget 19.5M (allowed now 19.5M, 9% of period); remaining items 19。這小時完成 c1020 佐鳥籠目（主角群 27/32）、mirrors、scene0（world 20/25），正在 life:c1037。佇列繼續，autobackup 正常。
- 11/20 11:54（台灣）檢查：used 9.1M / budget 19.5M (allowed now 19.5M, 13% of period); remaining items 16。這小時完成 c1037 里見那由他（主角群 28/32）、historical-magical-girls、puella-historia（world 22/25），正在 life:c2007。佇列繼續，autobackup 正常。
- 11/20 12:55（台灣）檢查：used 12.3M / budget 19.5M (allowed now 19.5M, 18% of period); remaining items 12。這小時完成 c2007 百江渚、tart-magica-france、multiverse（world 24/25），c3003 都雛乃編輯收尾中（頁面已存、檢查通過；主角群 30/32）。預估 14:54 檢查時到 STOP 線、在代理交接時停。autobackup 正常。
- 11/20 13:54（台灣）檢查：used 15.4M / budget 19.5M (allowed now 19.5M, 22% of period); remaining items 9。這小時完成 c3003 都雛乃、c2009 愛生眩（主角群 31/32）、record-cosmology（world 25/25 完成）、embryo-eve（systems 20/28），正在 kimochi。開背景監看 tools/budget_watch.sh：用量到 STOP 線（18M）後、下一個代理開始時 TaskStop 佇列 wcobztxyx。
- 11/20 14:54（台灣）檢查：used 18.0M / budget 19.5M (allowed now 19.5M, 26% of period); remaining items 5。這小時完成 kimochi、mind-and-memory-magic（systems 23/28）、c1023 笠音青（主角群 32/32 全部完成），正在 magic-interactions。budget_watch bumir745b 即將到 STOP 線，magic-interactions 寫完、下一個代理開始時停佇列。
- 11/20 15:14（台灣）：用量到停止線（budget_watch 06:56 UTC 觸發），15:13 time-magic 剛開始時 TaskStop 佇列 wcobztxyx（time-magic 沒有暫存檔）。本輪（08:51–15:13）完成：角色頁 7 頁（c1011 c1020 c1037 c2007 c3003 c2009 c1023，主角群 32/32 全部完成）、專題 dream-and-story-worlds yukuni-folklore other-cities mirrors scene0 historical-magical-girls puella-historia tart-magica-france multiverse record-cosmology embryo-eve kimochi mind-and-memory-magic magic-interactions memory-and-inheritance（world 25/25、systems 24/28）。用量約 18.8M 非快取 tokens（估週額度約 12.5%）。到 11/21 08:00（台灣）不再開新的，等使用者指示；剩 systems 4 篇（time-magic time-travel-rules law-of-cycles-ultimate-devil variant-forms）、一般角色 130、變體 12、potential 8。
- 11/20 15:48（台灣）使用者截圖：週已用 61%（剩 39%，剛好達標；週六 20:59 重置）、窗口 43%（17:29 重置）。校準（本帳號）：08:50–15:13 代理 18.8M 非快取 tokens ≈ 週 14%（47→61），所以**週 1% ≈ 134 萬 tokens**；窗口 12:29 起 7.9M ≈ 43%，所以**窗口 1% ≈ 18.4 萬**、整窗 ≈ 1840 萬 ≈ 週 13.7%。1 個代理約每小時 3.0M ≈ 週 2.2%/小時、窗口 16%/小時。下次設 budget_M 用 134 萬/1%（主工作階段本身的用量也算在內，已含在這個比例裡）。
- 11/20 15:54（台灣）暫停中檢查：used 18.8M / budget 19.5M (allowed now 19.5M, 31% of period); remaining items 4，STOP。autobackup 因工作者重啟停了，已重開。到 11/21 08:00 不開新工作。
- 11/20 16:00（台灣）使用者指示：最後備份、寫好狀態、停止定時檢查。已刪除排程 trig_018W2Rx5uxHAjFJkuZRpTiaf，停掉 autobackup 與所有監看，沒有工作流在跑。HANDOFF.md 新增 2.8（目前停點、續跑步驟、pace.py／budget_watch.sh 用法、用量校準），進度表已更新。任一帳號說「繼續」都從 HANDOFF 2.8 接手。
- 11/20 22:10（台灣，原帳號 session_0162q2rP4GzG7eJL9Ma7V6PZ）使用者截圖 22:05：本帳號週 93%（23:00 重置）、窗口 6%。使用者要求剛好用完。先把 data 分支同步到本地（另一帳號 16:00 停，主角群 32/32、world 25/25、systems 24/28）。開 3 條各 1 個代理：w6h1llyz5（time-magic → time-travel-rules → c1038）、whs1lood6（law-of-cycles-ultimate-devil → variant-forms → c3043）、wai7vnvbe（c1026 → c3010 → c1018，一般角色 batch_singles 前幾項）。3 個代理約 50 分鐘 ≈ 7.5M tokens ≈ 週 5–5.6%，目標約 98–99%。23:00 後還沒寫完的就讓它寫完（用新一週額度，量很小）。autobackup 已開。
- 11/20 22:36（台灣）使用者截圖 22:35：週 96%、窗口 31%。3 個代理約每小時週 6%。已完成 time-magic、time-travel-rules、law-of-cycles-ultimate-devil、variant-forms（systems 28/28）、c1026、c3010；三條都在最後一項（c1038、c3043、c1018）。預估 23:00 約 98–99%，不再加。
- 11/20 22:40（台灣）三條都完成：systems 4 篇（time-magic time-travel-rules law-of-cycles-ultimate-devil variant-forms → systems 28/28）、一般角色 5 位（c1038 c3043 c1026 c3010 c1018 → single 5/130）。沒有工作流在跑，autobackup 已停（避免跟另一帳號衝突），最後一次手動推上 data。剩：一般角色 125（batch_singles 會自動跳過已完成）、變體 12、potential 8。
- 11/20 22:43（台灣）使用者要求再寫：c3005 常盤七香（w3gj7s6z6），再加 5 個各 1 代理：c1041 c1031 c1022 c3006 c1029（w5qo2716x wqvf2d4iz w21k5cdtk w1q0xaigm wp5iimo6s）。共 6 個代理同時跑約 15 分鐘，估週 +3%，接近 100%；寫手每節存檔，若撞上限 23:00 重置後可接續。
- 11/20 22:55（台灣）6 位全部完成：c3005 c1041 c1031 c1022 c3006 c1029（一般角色 11/130）。手動推上 data。
- 11/21 11:49（台灣，帳號 B，session_016TELh9vfry77r18XwpXV3D）使用者截圖 11:46：窗口 30%（12:49 重置）、週 65%（今天 20:59 重置）。要求 12:40 前用完這個窗口。同步 data（另一帳號 11/20 晚上做完 systems 28/28、一般角色 11/130）。開 5 條一般角色、各 1 個代理（batch_singles 前 15 項，每條 3 位）：wfhtmgxzo(wf_f570c1e6-1c2) ws1t0bjwb(wf_f3303da9-a97) wq84xp8gz(wf_954d6f13-6d5) w0l691fu0(wf_73be9ca9-771) wpbfowxa9(wf_0cd57590-a17)。窗口剩 70% ≈ 12.9M；監看 lane_watch.py：04:35 UTC 或 03:50 起用到 12M 時，各條在代理交接時停。autobackup 已開。
- 11/21 11:52（台灣）使用者：午睡、只用這個窗口，下午額度留給自己的專案。改成 12:35 起各條交接時停、12:40 還在跑的硬停（寫手每節存檔，可續寫）。12:40 後不再開任何工作，最後備份後停 autobackup。
- 11/21 12:15（台灣）：第 5 條（wf_0cd57590-a17）25 分鐘寫完 c3026 c3046 c1036；12:14 只用 4.9M（預估 12:40 約 80%）→ 加開 6 條各 1 代理（wo0tkh92m w731b8x8j w22ctgx8x wv1s104b9 wwtjrv5w1 wnt0t1y0m，batch_singles 第 16–33 項）。停止規則改為：12:40 或 03:50 起用到 12.0M 時全部硬停（寫手每節存檔）。
- 11/21 12:16（台灣）使用者截圖 12:15：窗口 71%、週 70%。11:46→12:15 窗口 +41% 對應代理 5.06M → 這次**窗口 1% ≈ 12.3 萬**（比 11/20 的 18.4 萬少很多，原因不明：可能使用者同時在用，或計算方式不同；之後以截圖為準、保守估）。立刻停掉剛開的 5 條（wwtjrv5w1 wnt0t1y0m wv1s104b9 w731b8x8j w22ctgx8x，剛開始幾分鐘），保留舊 4 條（各在第 3 位）+ wo0tkh92m。硬停上限改為 03:50 起 7.9M（約窗口 96%）或 12:40。
- 11/21 12:17（台灣）：查證被停的 5 個代理各只跑 1 分多鐘、合計 0.87M、沒有任何暫存檔（先前說「浪費很少、暫存檔會接著用」是錯的，已向使用者更正）。教訓寫進 HANDOFF 2.8。
- 11/21 12:20（台灣）：為避免硬停再浪費，取消 7.9M 硬停與 12:40 硬停；剩 3 位（c1027 c1039 c3012）寫完為止，wo0tkh92m 在 c3012 寫完、下一位開始時停（lane_watch borragz8b）。
- 11/21 12:23（台灣）使用者截圖 12:23：窗口 80%（12:50 重置），要求用完不是留。12:15→12:23 +9% ≈ 1.69M → 窗口 1% ≈ 18.8 萬（與 11/20 一致；11:46→12:15 的 12.3 萬可能含工作階段開頭與使用者自己的用量）。wo0tkh92m 不停，讓它寫完 c3012 c3018 c3044；加開 wdtg1sw5j（c1043 c3016）、wjo3ue410（c1032），都讓它們自然結束，不硬停，目標約 95–97%。
- 11/21 12:24（台灣）使用者：超過 12:50 不行、停止也不行。純美雨 c3012 完成。現在 4 個代理：c3018（之後 c3044）、c1043（之後 c3016）、c1032、加開 wgb1rsau5 c3021（只 1 位）。每位約 10–11 分鐘，預計 12:46 前全部寫完；用量約 7.06M→估 93–97%。
- 11/21 12:28（台灣）使用者規定：不准自己停下執行中的代理，要使用者允許。已寫進 data 分支 CLAUDE.md、HANDOFF 2.8，並在工作目錄 .claude/settings.local.json 把 TaskStop 設成 ask（系統會先問使用者）。
- 11/21 12:33（台灣）使用者：還剩 10%（12:33）。c1032、c3021 完成。實測每位單人角色約 0.43M ≈ 窗口 2.3%。剩 c3044、c3016 約 4.6% → 約 95%，所以加 1 位 c3028（w0citrm5i），目標約 97%、12:46 前全部寫完。
- 11/21 12:47（台灣）本窗口結束：11:50–12:47 完成一般角色 23 位（c3009 c1044 c1030 c4021 c3011 c1027 c1019 c1035 c1039 c1034 c1013 c3007 c3026 c3046 c1036 c3012 c3018 c3044 c1043 c3016 c1032 c3021 c3028），全部 check_page 通過（c3026 只有資訊欄日文名「静海」被誤報）。一般角色 34/130（剩 96），變體 0/12，potential 0/8。代理用量 03:50 起 9.85M。實測：單人角色每位約 0.43M ≈ 窗口 2.3%、8–11 分鐘。沒有工作流在跑，autobackup 停止，下午不跑。
- 11/21 15:57（台灣）使用者要求 10 條 × 3 項。截圖 15:56：窗口 8%（17:59 重置）。batch_singles 前 30 項（37 位，7 項是兩位合寫），預估窗口 +75–85%。開 10 條各 1 代理：w0s4bkdwa wggwo8jsp wyt0hcl6k wzwlzmztc w4zhnonvx w8qc1dgfb w6h38uu8s woe3kjc07 w3iksd6hj wxgf4ngdh（args 在 work/lane6_0..9.json）。autobackup 已開。不會自己停任何代理。
- 11/21 16:56（台灣）使用者截圖 16:55：窗口 82% → 校準窗口 1% ≈ 19.5 萬。10 條中 9 條完成（c3047 還在寫）。使用者同意加開：3 條各 1 項（兩位合寫）：w25mx6bhm（c4029+c3040，手打參數漏了 files，日文名正確，寫手會自己 Grep）、wfllriuoa（c4031+c3050）、wh6rznfvt（c1051+c3030）。預估 +11–13%，約 96–97%，17:15–17:20 寫完。
- 11/21 17:14（台灣）本窗口結束：15:56–17:14 完成一般角色 43 位（10 條 × 3 項 37 位 + 加開 6 位），全部 check_page 通過。一般角色 77/130（剩 53），角色頁共 109 頁。代理用量 15:56 起 16.34M ≈ 窗口 84%（1% ≈ 19.5 萬）→ 估窗口約 92%。實測：10 條同時跑約 35 分鐘完成 3 項；兩位合寫一項約 0.3M、15–18 分鐘，比分開寫省。沒有工作流在跑，autobackup 停止。
- 11/21 17:14（台灣）使用者截圖：窗口 93%（18:00 重置），推估 92%，準確。
- 11/21 17:15（台灣）使用者同意加開 3 項（兩位合寫）：wpf11g0jf（c3052+c3039）waxap7y2t（c3038+c1052）w4mj0snjn（c3056+c3048）。預估 +4.5%，約 97–98%，17:35 左右寫完。autobackup 重開。
- 11/21 18:16（台灣）17:17 加開的 3 項在約 17:28 撞 5 小時上限（預估 97–98% 錯了：93% 時剩 7%，3 項各約 0.25–0.28M 就到頂，兩位合寫的單價被低估）。每項第一位已完成並通過（c3052 c3038 c3056），第二位留下草稿（c1052 7 節、c3048 5 節、c3039 0）。工作者重啟。使用者說繼續：18:16 用新窗口重開同 3 項（wy8o6kmnd wztt38xj1 wybknc37m），寫手會跳過已完成的、沿用草稿。autobackup 重開。
- 11/21 18:27（台灣）使用者想看實際內容：用 site-wiki 的 build.py 以 /home/user/work/content 建置（pages=114 arts=54，時間線未寫），發布為私人 Artifact 預覽 https://claude.ai/artifact/WCeREzxFzvbiQwEew8rfJV（之後在同一工作階段用同路徑重新發布可更新；別的工作階段用 url 參數）。
- 11/21 18:27（台灣）重開的 3 項全部完成（c3039 c1052 c3048，沿用草稿；c3052 c3038 c3056 沒重寫）。一般角色 83/130（剩 47），角色頁共 115 頁。沒有工作流在跑，autobackup 停止。
- 11/21 18:40（台灣）使用者截圖：窗口 6%（23:09 重置）、週 88%（20:59 重置），要求 20:30 前用完。週剩 12% 是限制（≈ 窗口 88% ≈ 1500 萬）。第一批：一般角色剩 47 位（batch_singles 17 項）分 9 條：wholasvq5 wp2busbz2 wrczz0u2q wq59bke4i w0aq7kedb wr0iqiolo wwu9eyjby wzjhm992p weiyert1l。19:45 左右請使用者截圖，再決定變體 12 位要寫多少。autobackup 已開。
- 11/21 19:10（台灣）第一批 9 條全部完成：一般角色 130/130 全部寫完（角色頁共 162 頁）。18:39 起代理用 10.63M ≈ 週 7.9%（1%≈134萬）→ 估週約 96%。變體 12 位（本體彙整 120–300KB，每位估 0.8–1.2M ≈ 週 0.6–0.9%）等使用者截圖再開。
- 11/21 19:18（台灣）使用者截圖 19:18：週 95%、窗口 58%。校準：88→95% ≈ 10.7M → 週 1% ≈ 150 萬。變體第一批 6 位（本體資料最小的）：c4004 c4028 c2402 c1109 c1133 c2602（w832v3be4 wjkwcqgfq wiixjoua4 wwylklj9d w6oas1uqn wc9h9y2ye），預估到約 98%，19:40 左右完成；之後看截圖再決定剩 6 位（c2003 c2301 c2503 c1104 c2105 c2601）。
- 11/21 19:24（台灣）變體實測每位 0.23–0.38M（≈ 週 0.2%）。開剩下 6 位：c2003 c2301 c2503 c1104 c2105 c2601（wkpjb8nld wynxstiey wqbczey5t wrlckbyy8 wpgfcewnh wubjk3dse），預估週到約 98%，19:35 左右完成。
- 11/21 19:35（台灣）變體 12 位全部完成 → **角色頁 174/174 全部寫完**（multi 32、single 130、variant 12）。19:18 起用 4.47M ≈ 週 3% → 估週約 98%。剩：potential 8 篇（角色頁已齊，可以寫了）、最強論、條目頁 622、時間線、固有魔法表、首頁、辭典、查核、建置發布。

# 第四輪（原帳號，工作階段 session_0162q2rNzhvH1gMXcrY7McAe，2026-11-24 起）
- 11/23 23:51（台灣）使用者截圖：窗口 24%（11/24 02:00 重置）、週 18%（週五 23:00 重置）。指示：繼續按順序寫，2 個代理跑到 11/24 06:00；算出會超過就用 1 個。計算：2 個代理 ≈ 窗口 32%/小時 → 02:00 前約 85–90%（可以）；02:00–06:00 新窗口 4 小時 2 個代理 ≈ 128%（會撞上限）→ 02:00 後改 1 個（≈ 64%）。週約 +17%。
- 11/23 23:56（台灣）：環境還原。開 wlrnr9id3（run wf_194aa41f-48f）：potential 8 篇分 2 條、各 1 代理（witch-forms→fusion-forms→combos→system-collisions；doppel-evolution→magic-limits→ascension→unanswered）。素材另建 work/plan/potential_pages.md（174 頁「未現的可能」）、potential_notes.md（筆記 potential 1670 條）。autobackup 已開（Claude-Session 換成本工作階段）。
- 準備第二條（1 個代理）：tools/queue2_workflow.js + work/queue10.json：最強論（3 位分析者各讀 power_pages_1..3.md ＋ work/agg/feats.md〔筆記 feats 2133 條〕，再 1 位綜合者 → content/articles/strongest.json），之後條目頁 135 項（entities.json 順序；彙整 ≥20KB 單獨一項，其餘每項 ≤8 條、合計 ≤45KB；已有專題深入寫的條目寫精簡版）。potential 那條跑完後開。
- 停止方式（不中斷任何執行中的代理）：queue2 每個代理第一步檢查 /home/user/work/STOP_QUEUE，存在就只回 STOPPED，腳本在交接時結束。背景 tools/stop_at.sh 會在 11/24 05:40（台灣）建立這個檔，05:40 前開始的那項讓它寫完（約 06:00 前後結束）。工作者重啟後 stop_at.sh 會消失，要重開。下次開 queue2 前先刪掉 STOP_QUEUE。
- 排程：01:50（台灣）檢查 trig_01G34homfZurxmd5R8YLuEw6（看 potential 是否完成、開 queue2、確認背景程序）。
- 11/24 00:1x（台灣）使用者：這個帳號的訂閱這個月停（約 7 天後、11/30 左右結束）。剩下可用：本週（週五 11/27 23:00 重置前，截圖時剩 82%）、下週（11/27 23:00 起到訂閱結束）、一次「完整重置」卡（12/11 到期，但訂閱先結束，所以要在結束前用掉；按鈕要使用者自己按）。
- 11/24 00:07（台灣）使用者決定：06:00 後不停、1 個代理連續跑；每週留 20% 給使用者；訂閱 11/30 結束（時間不明，保守當 11/30 00:00）；主要工作做完後的剩餘額度到時再問。
  計畫：本週剩 82% − 留 20% → 百科可用約 62%，1 個代理（週 2.2%/小時）約到 11/25（週三）凌晨用完 → 請使用者按「完整重置」（卡要在週五 23:00 前用完，否則被自然重置吃掉；按下後百科再用 80%，約 36 小時）→ 週五 23:00 新一週 80%，到 11/29 晚上用完。
  已取消 06:00 的 stop_at.sh，改成 tools/budget_stop.sh 2026-11-23T15:50 80（代理從 23:50 起用到 80M ≈ 週 60% 就建 STOP_QUEUE，queue2 在交接時停）。每小時檢查排程 trig_01RTToF1qMLuzKAUWfpARpKL（每小時 :06）。01:50 單次檢查已刪。
- 11/24 00:33（台灣）potential 8/8 完成（wlrnr9id3，23:56–00:34，8 代理合計 1.88M tokens，平均每篇 0.23M、各約 9 分鐘；全部 check_page 通過）。開 queue2：wn25isp15（run wf_cb19dbd5-088），1 個代理；args 是 work/queue10_args.json（ENT 提示從 work/queue10.json 的 items[n].ents 取條目資料）。順序：最強論（analyst1–3 → synth）→ 條目 135 項。週額度是限制、不是窗口，所以 02:00 前不另開第二條。
- 11/24 00:50（台灣）使用者把設定資料集 1–4 卷推到 doppel-ref 分支（vol1–4/pNNN.jpg，共 1112 頁、601MB，README 說明）。解到 /home/user/ref（工作者重啟後要重新 git archive origin/doppel-ref 解開）。版面：每位角色約 5–6 頁（介紹頁、服裝、設計稿、金框魔女化身頁「〇〇のドッペル／その姿は、〇〇」＋說明文）；vol4 p146 起是「DOPPEL WITCH」魔女化身畫廊。用左側金色邊框偵測出候選 169 頁（work/plan/doppel_ref/gold_pages.json）。
  開 w8jla8m1m（run wf_7ecebcc8-943）：魔女化身頁轉錄，1 個代理、7 組依序（v1 v2a v2b v3a v3b v4a v4b），輸出 work/plan/doppel_ref/<組>.jsonl（vol、page、doppel、form、text 日文逐字、who_jp、who、variant、notes）。跟 queue2 同時跑（共 2 個代理）。轉完再決定怎麼補進角色頁（「戰鬥與魔女化身」小節＋資訊欄，出處標「設定資料集」）。
- 11/24 01:07（台灣）每小時檢查：autobackup、budget_stop 正常。queue2 在跑最強論綜合者（3 份分析完成，綜合者已存 8 節）；條目頁 0/622。魔女化身轉錄 70 頁（v1 23、v2a 18、v2b 19、v3a 進行中）。代理用量 23:50 起 7.08M / 80M。
- 11/24 01:31（台灣）魔女化身轉錄完成（w8jla8m1m，00:50–01:30，7 代理 1.29M tokens）：169 頁全部轉錄、0 頁略過、0 處〔?〕。合併檔 work/plan/doppel_ref/all.jsonl。174 個角色頁中 138 位有對應（含換裝版本）；沒有的 36 位多是 Q 版、Scene0、聯動、圓神／惡魔焰等特殊型態，和設定集沒收錄的後期角色（二木組等）。vol4 p169–170 屬黑羽根（無角色頁）。vol4 p176–228 是魔女圖鑑（魔女名、性質、手下），p229 起是訪談，尚未轉錄。
- 11/24 02:06（台灣）每小時檢查：背景程序正常。最強論完成（content/articles/strongest.json，check_page 通過）。條目頁 23/622（佇列第 1–10 項附近）。代理用量 23:50 起 13.04M / 80M（≈ 週 9–10%）。
- 11/24 03:06（台灣）每小時檢查：背景程序正常。條目頁 53/622。代理用量 23:50 起 15.72M / 80M（這小時約 2.7M，1 個代理）。
- 11/24 04:06（台灣）每小時檢查：背景程序正常。條目頁 94/622。代理用量 18.16M / 80M。
- 11/24 05:06（台灣）每小時檢查：背景程序正常。條目頁 118/622。代理用量 20.71M / 80M。
- 11/24 05:53（台灣）容器重啟，queue2（wn25isp15）中斷。檔案都在（條目頁 146/622，佇列第 1–31 項完成）。重開 autobackup、budget_stop（同參數 15:50 UTC 起 80M，目前 23.02M）。用剩下 104 項重開 queue2：won91k2hu（run wf_78238203-48d，args work/queue11_args.json，從第 32 項 e-satomi-tasuke 開始）。
- 11/24 06:07（台灣）每小時檢查：背景程序正常，queue2（won91k2hu）在跑。條目頁 148/622。代理用量 23.64M / 80M。
- 11/24 07:07（台灣）每小時檢查：背景程序正常，queue2 在跑。條目頁 162/622。代理用量 26.43M / 80M。
- 11/24 07:08（台灣）使用者截圖：週 36%（週五 22:59 重置）、窗口 2%（11:59 重置）。23:51→07:08 週 +18% ≈ 代理 26.6M → 週 1% ≈ 148 萬。budget_stop 改成 88M（≈ 週 77–78%，留給主對話與誤差）。
- 11/24 07:10（台灣）使用者：魔女化身補進角色頁。開 wlhhxexhy（run wf_71989f3c-d80）：138 位角色分 10 組、1 個代理依序（work/plan/doppel_ref/by_page.json、groups.json）。每位改資訊欄「魔女化身」列＋battle 小節末加「### 設定資料集中的魔女化身」（中譯名＋日文、其姿、說明文改述 2–4 句＋10–40 字日文引文），修正其他小節的矛盾說法。新出處格式 {{src:設定資料集 N巻 pNNN|引文}}，check_page.py 已接受（site build 會顯示為無劇情連結的出處）。譯名規則「〇〇のドッペル」→「〇〇之魔女化身」。
  跟 queue2 同時跑（2 個代理）。5 小時窗口保護：tools/window_guard.sh 2026-11-23T22:59 2026-11-24T03:59 17（窗口 06:59–11:59 台灣，代理用到 17M ≈ 窗口 90% 就建 STOP_QUEUE，兩條都會在交接時停；11:59 後刪 STOP_QUEUE 重開）。每小時檢查排程的提示已更新。
- 11/24 08:07（台灣）每小時檢查：背景程序正常。條目頁 177/622；魔女化身補寫 112/138 頁。11-24T00:03 used 31.69M / 88M；11-24T00:03 window used 5.41M / 17M (window 2026-11-23T22:59..2026-11-24T03:59)。
- 11/24 08:15（台灣）魔女化身補寫完成（wlhhxexhy，07:10–08:15，10 代理 1.87M tokens）：138/138 頁都有「設定資料集中的魔女化身」小節與資訊欄更新，check_page 只剩 2 個日文名的簡體字誤報（c3026 静海、c4035 奏遥香）。c3030、c3034 是畫廊頁沒標角色名，寫手看圖判斷並在頁面註明。現在只剩 queue2 在跑（1 個代理）。
- 11/24 09:07（台灣）每小時檢查：背景程序正常，queue2 在跑。條目頁 195/622；魔女化身補寫 138/138 完成。11-24T01:03 used 34.51M / 88M；11-24T01:04 window used 8.24M / 17M (window 2026-11-23T22:59..2026-11-24T03:59)。
- 11/24 10:07（台灣）每小時檢查：背景程序正常，queue2 在跑。條目頁 223/622。11-24T02:03 used 36.83M / 88M；11-24T02:04 window used 10.55M / 17M (window 2026-11-23T22:59..2026-11-24T03:59)。
- 11/24 11:07（台灣）每小時檢查：背景程序正常，queue2 在跑。條目頁 259/622。11-24T03:04 used 38.99M / 88M；11-24T03:04 window used 12.72M / 17M (window 2026-11-23T22:59..2026-11-24T03:59)。10:44 使用者截圖：窗口 63%（12:00 重置）、週 44% → 窗口 1% ≈ 19.1 萬、週 1% ≈ 146 萬（與早上一致）。已排好 12:00 起新窗口的 window_guard（04:00–09:00 UTC，17M），約 11:59 自動啟動。
- 11/24 12:07（台灣）每小時檢查：背景程序正常，queue2 在跑。條目頁 292/622。11-24T04:04 used 41.01M / 88M；11-24T04:01 window used 0.06M / 17M (window 2026-11-24T04:00..2026-11-24T09:00)。
- 11/24 13:06 台灣：三個背景程式正常、無 STOP_QUEUE；條目頁 e=330/622（+38）；魔女化身補寫 138/138 完成；budget 43.02M/88M；window 1.99M/17M（04:00..09:00 UTC）
- 11/24 14:06 台灣：三個背景程式正常、無 STOP_QUEUE；條目頁 e=370/622（+40）；魔女化身補寫 138/138 完成；budget 45.28M/88M；window 4.34M/17M（04:00..09:00 UTC）。使用者提到本地有半成品「魔紀回憶站」（百合向），百科主線完成後評估結合；尚未上傳。
- 11/24 15:07 台灣：三個背景程式正常、無 STOP_QUEUE；條目頁 e=409/622（+39）；魔女化身補寫 138/138；budget 47.28M/88M；window 6.33M/17M（04:00..09:00 UTC）。
- 11/24 16:06 台灣：三個背景程式正常、無 STOP_QUEUE；條目頁 e=430/622（+21，進入大條目）；budget 49.49M/88M；window 8.54M/17M；下一窗口 window_guard 已排 16:59 啟動（09:00..14:00 UTC）。
- 11/24 17:06 台灣：背景程式正常（window_guard 已換到 09:00..14:00 UTC）、無 STOP_QUEUE；條目頁 e=450/622（+20）；budget 51.73M/88M；window 0.12M/17M；已排 21:59 啟動下一窗口 window_guard（14:00..19:00 UTC）。
- 11/24 18:06 台灣：背景程式正常、無 STOP_QUEUE；條目頁 e=474/622（+24）；budget 54.17M/88M；window 2.55M/17M（09:00..14:00 UTC）；21:59 window_guard 已排。
- 11/24 19:07 台灣：背景程式正常、無 STOP_QUEUE；條目頁 e=488/622（+14，地點類大條目）；budget 56.45M/88M；window 4.81M/17M（09:00..14:00 UTC）；21:59 window_guard 已排。
- 11/24 20:07 台灣：背景程式正常、無 STOP_QUEUE；條目頁 e=519/622（+31）；budget 58.59M/88M；window 6.98M/17M（09:00..14:00 UTC）；21:59 window_guard 已排。
- 11/24 21:09 台灣：背景程式正常、無 STOP_QUEUE；條目頁 e=554/622（+35）；budget 60.76M/88M；window 9.11M/17M（09:00..14:00 UTC）；21:59 window_guard 已排。
- 11/24 21:3x 台灣：準備時間線（HANDOFF 6.3）：tools/tl_prep.py 把 timeline_raw 切成 11 份 work/plan/timeline/<份>.jsonl（+units.json）：history、other_world、scene0、part1、pre_story_a/b、part2_a/b、event_a/b、unknown；寫手輸出 content/timeline/<份>.json（每事件多 k 排序鍵），後半份讀前半份併重複；unknown 份歸時代並寫總導言 intro.json。工作流腳本 tools/timeline_workflow.js（1 代理、STOP_QUEUE 閘），檢查工具 tools/tl_check.py。queue2 完成後接著開，args {items:[history,other_world,scene0,pre_story_a,pre_story_b,part1,part2_a,part2_b,event_a,event_b,unknown]}。
- 11/24 22:08 台灣：背景程式正常、無 STOP_QUEUE；條目頁 e=580/622（+26）；budget 63.62M/88M；window 0.21M/17M（14:00..19:00 UTC）；已排 02:59 啟動下一窗口 window_guard（19:00..00:00 UTC）。
- 11/24 23:07 台灣：背景程式正常、無 STOP_QUEUE；條目頁 e=608/622（+28，魔女條目）；budget 66.36M/88M；window 2.85M/17M（14:00..19:00 UTC）；02:59 window_guard 已排。
- 11/24 23:2x 台灣：queue2（won91k2hu）完成，條目頁 622/622（43 頁 check_page 只有日文新字體誤報）。queue2 全程 104 代理、22.0M。開時間線工作流 whvdu7iuf（run wf_ee2f0ae6-15e，腳本 /home/user/magireco/.claude/timeline_workflow.js＝tools/timeline_workflow.js），11 份。
- 11/25 00:07 台灣：背景程式正常、無 STOP_QUEUE；條目頁 622/622；時間線 3/11（history 296 條、other_world 137、scene0 185，tl_check 都過）；budget 68.93M/88M；window 5.37M/17M（14:00..19:00 UTC）；02:59 window_guard 已排。
- 11/25 01:07 台灣：背景程式正常、無 STOP_QUEUE；時間線 6/11（pre_story_a 384、pre_story_b 241、part1 348，tl_check 都過），part2_a 進行中；budget 70.99M/88M；window 7.69M/17M（14:00..19:00 UTC）。
- 11/25 03:07 台灣：01:10 左右撞到 5 小時窗口真上限（resets 19:00 UTC），時間線工作流 whvdu7iuf 完成 6/11 後其餘 5 份 FAILED（part2_a 已有 6 份暫存）。代理在 14:00–17:11 窗口只用 7.94M 非快取（cost 加權 49.6M），遠低於 22:59 窗口 63% 時的 12.1M → 有其他用量（推測使用者在別處用同帳號），週額度估計不可靠。容器 19:06 UTC 重啟，已重開 autobackup、budget_stop(88)、window_guard(19:00..00:00,17)。未重開時間線，推播請使用者給用量截圖再決定。
- 11/25 04:07 台灣：暫停中（等使用者截圖）；背景程式正常；時間線 6/11；11-24T19:08 used 71.23M / 88M；11-24T19:08 window used 0.00M / 17M (window 2026-11-24T19:00..2026-11-25T00:00)
- 11/25 05:07 台灣：暫停中（等使用者截圖）；容器每小時閒置回收後重啟，暫停期間不重開背景程式（沒有代理在跑），重開工作流時再一併開。時間線 6/11。
- 11/25 06:07 台灣：暫停中（等使用者截圖）；時間線 6/11。
- 11/25 07:07 台灣：暫停中（等使用者截圖）；時間線 6/11。
- 11/25 08:07 台灣：暫停中（等使用者截圖）；時間線 6/11。
- 11/25 09:07 台灣：暫停中（等使用者截圖）；時間線 6/11。
- 11/25 10:07 台灣：暫停中（等使用者截圖）；時間線 6/11。
- 11/25 10:4x 台灣：使用者截圖 10:41：週 79%（週五 22:59 重置）、窗口 1%（12:59 重置）。昨晚撞窗口上限是使用者在本地用同帳號。使用者指示：繼續跑，週額度用完再按完整重置（本週不再保留 20%）。budget_stop 新基準 2026-11-25T02:42、上限 26M（≈ 週 97%，1%≈1.46M），到了推播請使用者按重置。重開時間線剩 5 份：part2_a、part2_b、event_a、event_b、unknown。window_guard 23:59..04:59 UTC，04:59..09:59 已排。
- 11/25 11:07 台灣：時間線 7/11（part2_a 390 條完成，part2_b 進行中）；11-25T03:03 used 0.88M / 26M；11-25T03:03 window used 0.88M / 17M (window 2026-11-24T23:59..2026-11-25T04:59)
- 11/25 12:1x 台灣：時間線工作流 w4oae0fnz 完成（part2_a 390、part2_b 328、event_a 340、event_b 297、unknown 210：208 歸時代、2 misc）。tools/tl_merge.py 合成 content/timeline.json：8 時代 3156 條。準備 plan/magic_rows.json（174）、plan/glossary_terms.json（2433 術語，排除與條目同名）。開收尾工作流 wa312da87（run wf_b1801c14-5ff，tools/final_workflow.js）：magic → glossary（輸出 plan/glossary_edits.json，之後 python 套用成 content/glossary.json）→ home。site-wiki worktree 在 /home/user/site-wt；試建 build.py（MJK_CONTENT=/home/user/work/content）成功：pages=796 arts=63 tl=3156 stories=617，0 未解析連結，dist 86.2MB（hant/hans 各 42M，最大檔 6.1MB）→ 發布要分兩次 publish（每次上限 64MB）。
- 11/25 12:06 台灣：收尾工作流進行中（magic.json 已產出，接著 glossary）；11-25T04:03 used 3.18M / 26M；11-25T04:03 window used 3.18M / 17M (window 2026-11-24T23:59..2026-11-25T04:59)
- 11/25 12:3x 台灣：收尾工作流 wa312da87 完成（magic 174 列 12 類；glossary 2433→留 131 條，drop 2215、merge 41、fix 126，已套用成 content/glossary.json；home intro 1339 字、path 12、facts 70），共 0.66M。開查核工作流 wt208758n（run wf_6ef55cf0-1a4，tools/verify_workflow.js）：86 頁（strongest、world/systems 專題 52、主角群篇幅最大 32 位角色頁），每頁挑 15–25 條回原文查證並直接修正，紀錄 work/verify/<id>.md。
- 11/25 12:5x 台灣：預覽版發布到 https://claude.ai/artifact/3NQhSg5MmCgvffjmtCYhAY（私人；v1 hant 資料、v2 hans 資料，分兩次 publish；檔案在 scratchpad/dist，之後重建要用同一個 file_path 重發）。截圖桌面＋手機無錯誤（本機測試要用 standalone.html，index.html 是給 Artifact 包的片段）。查核跑完後重建、重發同一網址。
- 11/25 13:07 台灣：查核 5/86；11-25T05:04 used 5.57M / 26M；11-25T05:03 window used 0.13M / 17M (window 2026-11-25T04:59..2026-11-25T09:59)；已排 17:58 啟動 window_guard（09:59..14:59 UTC）
- 11/25 14:06 台灣：查核 16/86；11-25T06:04 used 8.20M / 26M；11-25T06:03 window used 2.76M / 17M (window 2026-11-25T04:59..2026-11-25T09:59)
- 11/25 15:07 台灣：查核 27/86；11-25T07:04 used 10.97M / 26M；11-25T07:03 window used 5.51M / 17M (window 2026-11-25T04:59..2026-11-25T09:59)
- 11/25 16:07 台灣：查核 38/86；11-25T08:05 used 13.70M / 26M；11-25T08:04 window used 8.22M / 17M (window 2026-11-25T04:59..2026-11-25T09:59)
- 11/25 17:06 台灣：查核 50/86；11-25T09:05 used 16.68M / 26M；11-25T09:04 window used 11.21M / 17M (window 2026-11-25T04:59..2026-11-25T09:59)
- 11/25 18:06 台灣：查核 63/86；11-25T10:06 used 20.16M / 26M；11-25T10:03 window used 0.32M / 17M (window 2026-11-25T09:59..2026-11-25T14:59)；已排 22:58 window_guard（14:59..19:59 UTC）
- 11/25 19:07 台灣：查核 77/86；11-25T11:07 used 23.51M / 26M；11-25T11:03 window used 3.65M / 17M (window 2026-11-25T09:59..2026-11-25T14:59)
- 11/25 19:3x 台灣：查核工作流 wt208758n 完成 84 頁（14.2M）；漏列 start-here、story-map，另開 wp7vdmskv 補查。11-25T11:37 used 25.15M / 26M
- 11/25 20:0x 台灣：補查 start-here、story-map 完成（共 86/86，2379 條）。重建網站並重發預覽 v3（hant）v4（hans）。site-wiki 提交 fe9d8ea（site/content 全部內容）。data 分支 HANDOFF 加 2.9 節。週額度接近 97% 停止線，沒有工作流在跑；推播請使用者按完整重置，下一步第二輪查核。
- 11/25 20:07 台灣：沒有工作流在跑，等使用者按完整重置。查核 86/86。
- 11/25 21:07 台灣：沒有工作流在跑，等使用者按完整重置。
- 11/25 22:07 台灣：沒有工作流在跑，等使用者按完整重置。
- 11/25 22:5x 台灣：使用者按了完整重置，指示先做資訊欄格式統一（優先於 HANDOFF 2.9 的「等使用者標準」）。budget_stop 基準 2026-11-25T14:57 上限 110M（≈75% 週）；window_guard 2026-11-25T14:57..2026-11-25T19:57 17M（重置後窗口起點不確定，先從現在算）。
- 11/25 23:3x 台灣：格式統一完成（392 送審、259 改寫、168 頁＋magic），重建並重發預覽 v5/v6，site-wiki 已提交。11-25T15:17 used 0.84M / 110M
- 11/25 23:5x 台灣：使用者選「查大條目」。開第二輪查核 wgmz0fw7p（run wf_cc91bb1e-2ec），work/queue_verify2.json 311 項：其餘角色頁 142（大到小）、條目頁前 150 大（>13KB）、potential 8、時間線 11 份（紀錄 verify/tl-<份>.md）。verify_workflow.js 加了 kind tl。每小時檢查排程重新啟用。已排 03:56 window_guard（19:57..00:57 UTC）。
- 11/26 00:07 台灣：第二輪查核 7/311；11-25T16:03 used 2.60M / 110M；11-25T16:03 window used 2.60M / 17M (window 2026-11-25T14:57..2026-11-25T19:57)
- 11/26 01:07 台灣：第二輪查核 20/311；11-25T17:03 used 5.83M / 110M；11-25T17:03 window used 5.83M / 17M (window 2026-11-25T14:57..2026-11-25T19:57)
- 11/26 02:07 台灣：第二輪查核 33/311；11-25T18:04 used 9.09M / 110M；11-25T18:04 window used 9.09M / 17M (window 2026-11-25T14:57..2026-11-25T19:57)
- 11/26 03:06 台灣：第二輪查核 46/311；11-25T19:05 used 12.27M / 110M；11-25T19:05 window used 12.27M / 17M (window 2026-11-25T14:57..2026-11-25T19:57)
- 11/26 04:06 台灣：第二輪查核 58/311；11-25T20:05 used 15.24M / 110M；11-25T20:06 window used 0.53M / 17M (window 2026-11-25T19:57..2026-11-26T00:57)
- 11/26 05:07 台灣：第二輪查核 59/311；舊工作流 wgmz0fw7p 於 04:12 斷線（任務消失），以剩下 252 項重開 w4gpjnh1c（run wf_450f2747-5f1）；11-25T21:06 used 15.59M / 110M；11-25T21:06 window used 0.87M / 17M (window 2026-11-25T19:57..2026-11-26T00:57)
- 11/26 06:07 台灣：第二輪查核 64/311；w4gpjnh1c 的 verify:c3004 代理 21:46 UTC 呼叫 TaskStop（設定為 ask）等使用者批准而卡住，已推播請使用者批准；verify_workflow.js 加了禁止 run_in_background/TaskStop；11-25T22:07 used 16.90M / 110M；11-25T22:07 window used 2.18M / 17M (window 2026-11-25T19:57..2026-11-26T00:57)
- 11/26 07:07 台灣：第二輪查核 66/311（使用者已批准 TaskStop，佇列恢復）；排好 05:57..10:57 UTC 的 window_guard；11-25T23:02 used 18.33M / 110M；11-25T23:03 window used 3.62M / 17M (window 2026-11-25T19:57..2026-11-26T00:57)
- 11/26 07:20 台灣：使用者截圖（7:19）週 20%、窗口 14%（10:59 重設）。校準：週 1%≈1.0M（代理 19.63M=20%），窗口 1%≈0.19M（2.72M=14%，滿≈19M）。真實窗口 21:59..02:59 UTC，之後 02:59、07:59…；window_guard 改對齊（上限 17M）；budget_stop 改 2026-11-25T14:50 75M（＝週 75%）。
- 11/26 07:3x 台灣：使用者表示有另一個帳號可用，budget_stop 放寬為 90M（週約 90%）
- 11/26 08:07 台灣：第二輪查核 79/311；11-26T00:04 used 23.12M / 90M；11-26T00:06 window used 6.30M / 17M (window 2026-11-25T21:59..2026-11-26T02:59)
- 11/26 09:07 台灣：第二輪查核 89/311；11-26T01:04 used 25.44M / 90M；11-26T01:06 window used 8.67M / 17M (window 2026-11-25T21:59..2026-11-26T02:59)
- 11/26 10:07 台灣：第二輪查核 103/311；11-26T02:05 used 28.31M / 90M；11-26T02:02 window used 11.29M / 17M (window 2026-11-25T21:59..2026-11-26T02:59)
- 11/26 11:07 台灣：第二輪查核 116/311；排好 12:59..17:59 UTC window_guard；11-26T03:06 used 31.01M / 90M；11-26T03:04 window used 0.23M / 17M (window 2026-11-26T02:59..2026-11-26T07:59)
- 11/26 12:07 台灣：第二輪查核 133/311；11-26T04:06 used 34.11M / 90M；11-26T04:04 window used 3.32M / 17M (window 2026-11-26T02:59..2026-11-26T07:59)
- 11/26 13:07 台灣：第二輪查核 146/311；11-26T05:02 used 38.29M / 90M；11-26T05:05 window used 7.70M / 17M (window 2026-11-26T02:59..2026-11-26T07:59)
- 11/26 14:07 台灣：第二輪查核 154/311；11-26T06:03 used 39.99M / 90M；11-26T06:06 window used 9.40M / 17M (window 2026-11-26T02:59..2026-11-26T07:59)
- 11/26 15:07 台灣：第二輪查核 161/311；11-26T07:03 used 41.60M / 90M；11-26T07:07 window used 10.89M / 17M (window 2026-11-26T02:59..2026-11-26T07:59)
- 11/26 16:07 台灣：第二輪查核 161/311；11-26T08:04 used 41.60M / 90M；11-26T08:04 window used 0.00M / 17M (window 2026-11-26T07:59..2026-11-26T12:59)
- 11/26 16:07 台灣：發現 05:07 判斷錯誤——舊工作流 wgmz0fw7p(wf_cc91bb1e) 其實沒斷，與 w4gpjnh1c(wf_450f2747) 並行跑到現在。w4gpjnh1c 從 04:50 UTC 卡在 verify:e-grief-seed 的 TaskStop；舊的從 06:57 UTC 卡在 verify:e-al-chan 的 TaskStop。重複查核頁：c1109 c1701 c2103 e-kamihama e-hatenashi-mirrors（JSON 都有效）。161/311。等使用者決定。
- 11/26 17:1x 台灣：使用者同意後停掉 wgmz0fw7p 與 w4gpjnh1c，以剩下 150 項重開 wt9f01hgg（run wf_328d4dc1-ae2，新指示禁 TaskStop）。截圖 17:13：週 36%（代理 41.6M → 1%≈1.16M），窗口 1%（20:59 重設＝07:59..12:59 UTC，與 guard 對齊）。教訓：TaskGet 查不到工作流，不能用來判斷工作流是否還在；要看 subagents/workflows/<run>/ 檔案時間。
- 11/26 17:2x 台灣：使用者說額度用不完，同意兩條並行。第一條 wt9f01hgg（wf_328d4dc1-ae2）由前往後跑全部 150 項；第二條 wu0q6h1fx（wf_26682e00-0d9）由後往前跑 86 項（時間線→專題→條目到 e-ashitaya）。已完成的會被另一條跳過。
- 11/26 18:07 台灣：第二輪查核 174/311（兩條並行）；11-26T10:06 used 45.20M / 90M；11-26T10:05 window used 3.56M / 17M (window 2026-11-26T07:59..2026-11-26T12:59)
- 19:07 台灣：第二輪 190/311；兩條都在跑（一條 e-mitakihara，二條 potential-unanswered）；週 48.89M/90M，窗口 7.29M/17M（至 20:59）
- 20:07 台灣：第二輪 214/311；兩條都在跑（一條 e-hotel-feint-hope，二條 e-ryugasaki）；週 52.82M/90M，窗口 11.18M/17M（至 20:59）
- 21:08 台灣：第二輪 243/311；兩條都在跑（一條 e-folklore，二條 e-witch-symbol）；週 57.53M/90M，新窗口 0.35M/17M（12:59–17:59 UTC）
- 22:08 台灣：第二輪 273/311；兩條都在跑（一條 e-nikaido-haruto，二條 e-takarazaki）；週 62.94M/90M，窗口 5.76M/17M（12:59–17:59 UTC）
- 23:07 台灣：第二輪 308/311（剩 e-mizuna-masatsuna、e-nicolas-flamel、e-shizuki-hitomi，兩條都在跑）；週 68.91M/90M，窗口 11.73M/17M（12:59–17:59 UTC）
- 23:2x 台灣：第二輪查核 311/311 完成（第二條 wf_26682e00-0d9 結束，第一條只剩跳過已完成項）。tl_merge 3156 條；重建網站 pages=796；預覽重發 v7 hant、v8 hans；site-wiki 提交 18e1fbd；data 打 tag style-baseline。
- style-baseline tag 推送被拒（403），基準改記 commit 47e4a7b（HANDOFF 2.9 已註明）
- 23:2x 台灣：第一條 wf_328d4dc1-ae2 也結束（後段全為 skipped）。目前沒有工作流在跑；每小時檢查排程已停用。等使用者決定是否查 470 個小條目頁。
- 11/27 07:5x 台灣：容器曾被回收（背景程式消失），已重開。使用者截圖 07:43：週 56%（23:00 重置）、窗口 0%（12:40 重設）。校準：70.7M＝56% → 1%≈1.26M。budget_stop 改 120M；window_guard 改 23:40/04:40/09:40/14:40 UTC 窗口，17M。小條目頁查核（verify_small_workflow.js，6 頁一代理，每頁 8–12 條）：第一條 wf_f935f2cc-a4c（wgqq3ibls，79 組大→小），第二條 wf_06d45a50-2b2（wfn2sd6a4，40 組小→大）。每小時檢查排程已重新啟用。
- 11/27 08:0x 台灣：使用者要求 5 小時窗口用滿 → window_guard 上限改 18.5M（≈95%）。準備時間線第三輪（verify_tl3_workflow.js，queue_tl3.json laneA 34 段、laneB 24 段，每段 60 條挑 20–25 條沒查過的），小條目頁查完後接著開。使用者 11:00 台灣會自己看用量。
- 08:07 台灣：小條目頁 36/472（約 95 頁/小時，每頁約 45k）；兩條都在跑；週 72.38M/120M，窗口 1.62M/18.5M（23:40–04:40 UTC）
- 09:07 台灣：小條目頁 132/472；兩條都在跑；週 77.24M/120M，窗口 6.42M/18.5M（23:40–04:40 UTC）
- 10:07 台灣：小條目頁 216/472；兩條都在跑；週 81.49M/120M，窗口 11.08M/18.5M（23:40–04:40 UTC）
- 10:50 台灣：使用者截圖 10:48 窗口 87%（實測 14.4M → 100%≈16.5M）、週 67%（85.0M → 1%≈1.3M）。window_guard 改 15.7M（≈95%），窗口 04:39/09:39/14:39 UTC。使用者指示：時間線第三輪與時間線閱讀改版暫時擱置；小條目頁之後改排角色頁補查（verify_char3_workflow.js，紀錄 verify/<cid>-r3.md，依頁面大小由大到小）。
- 11:07 台灣：小條目頁 303/472；窗口 15.66M/15.7M → STOP_QUEUE，兩條做完手上這組就停；週 86.18M/120M。12:39 窗口重設後重開。
- 11:1x 台灣：第二條 wf_06d45a50-2b2 停在 STOP_QUEUE（29 組完成）。
- 11:2x 台灣：第一條 wf_f935f2cc-a4c 也停在 STOP_QUEUE（23 組完成）。兩條都已結束，等 12:39 窗口重設。
- 12:07 台灣：兩條都已停（STOP_QUEUE），小條目頁 310/472；等 12:42 提醒重開。
- 12:08 台灣：容器重啟，背景程式已重開（window_guard 04:39/09:39/14:39 UTC 15.7M 用 sleep 排好）。
- 12:44 台灣：容器又重啟，背景程式重開。刪 STOP_QUEUE，小條目頁剩 162 頁（27 組，queue_verify_small_r2.json）重開兩條：第一條 wf_cad16fe0-43f（任務 we86li19j，大→小 27 組），第二條 wf_09d8c486-acd（任務 w8ecgqjq3，小→大 14 組）。
- 13:07 台灣：小條目頁 347/472；兩條都在跑；週 88.71M/120M，窗口 1.72M/15.7M（04:39–09:39 UTC）
- 14:07 台灣：小條目頁 430/472；兩條都在跑；週 93.09M/120M，窗口 6.10M/15.7M（04:39–09:39 UTC）
- 14:25 台灣：使用者截圖 14:23 窗口 46%（實測 7.45M → 100%≈16.2M）、週 75%（94.44M）。window_guard 改 15.4M（≈95%）。
- 14:3x 台灣：小條目頁第二條 wf_09d8c486-acd 完成。角色頁補查第一條（大→小）開跑：wf_a4d17993-bec（任務 w2wc91yjx）。小條目頁第一條 wf_cad16fe0-43f 剩 2 組，結束後開角色頁補查第二條（小→大）。
- 14:4x 台灣：小條目頁 472/472 完成（第一條 wf_cad16fe0-43f 結束）。角色頁補查第二條（小→大 90 頁）開跑：wf_76a4ce36-cc0（任務 wbh653hjg）。
- 15:07 台灣：角色頁補查 11/174；兩條都在跑；週 97.48M/120M，窗口 10.48M/15.4M（04:39–09:39 UTC）
- 16:06 台灣：窗口到 15.4M → STOP_QUEUE；角色頁補查第一條 wf_a4d17993-bec 已停（14 頁）。17:42 重開。
- 16:07 台灣：角色頁補查第二條 wf_76a4ce36-cc0 也停了；兩條都已結束，補查 39/174。
- 17:05 台灣：使用者截圖 17:02 窗口 89%（實測 15.51M → 100%≈17.4M）、週 81%（102.5M）；使用者要求窗口貼緊用完。容器重啟，背景程式重開：budget_stop 改 124M；當前窗口 guard 17.0M，之後窗口（09:40/14:40 UTC）16.4M（留兩個代理收尾的量）。先開一條把這個窗口剩的 11% 用掉。
- 17:06 台灣：角色頁補查重開一條 wf_0d217013-ed5（任務 wfb1hcdc8，大→小 135 頁）用掉本窗口剩的量；17:42 提醒時加開第二條（小→大）。
- 17:43 台灣：角色頁補查第二條（小→大 67 頁）開跑：wf_9319a3d9-c25（任務 wsv8l66vq）。第一條 wf_0d217013-ed5 繼續跑。補查 44/174。窗口 09:40–14:40 UTC guard 16.4M。
- 18:07 台灣：角色頁補查 54/174；兩條都在跑；11-27T10:04 used 105.73M / 124M；11-27T10:05 window used 1.93M / 16.4M (window 2026-11-27T09:40..2026-11-27T14:40)
- 19:07 台灣：角色頁補查 77/174；兩條都在跑；11-27T11:05 used 110.18M / 124M；11-27T11:06 window used 6.39M / 16.4M (window 2026-11-27T09:40..2026-11-27T14:40)
- 20:07 台灣：角色頁補查 96/174；兩條都在跑；11-27T12:06 used 114.36M / 124M；11-27T12:02 window used 10.34M / 16.4M (window 2026-11-27T09:40..2026-11-27T14:40)
- 21:08 台灣：角色頁補查 116/174；兩條都在跑；11-27T13:08 used 118.34M / 124M；11-27T13:04 window used 14.27M / 16.4M (window 2026-11-27T09:40..2026-11-27T14:40)
- 21:5x 台灣：本週最後窗口用完。角色頁補查 128/174（3342 條，78% 正確）。重建網站 pages=796；預覽 v9/v10；site-wiki f425cd6；data 同步，HANDOFF 2.9 加「查核續做」並更新基準。週 120.35M（約 95%）。
- 22:37 台灣：使用者指示補查剩下 46 頁角色頁。容器重啟，背景程式重開：budget_stop 從 2026-11-27T15:00（週額度重置）起算 30M；window_guard 14:40–19:40 UTC 16.4M。刪 STOP_QUEUE，開兩條（大→小、小→大）。
- 23:07 台灣：角色頁補查 136/174；兩條都在跑；11-27T15:07 used 0.44M / 30M；11-27T15:05 window used 1.70M / 16.4M (window 2026-11-27T14:40..2026-11-27T19:40)
- 00:07 台灣：角色頁補查 156/174；兩條都在跑；11-27T16:03 used 4.42M / 30M；11-27T16:07 window used 5.95M / 16.4M (window 2026-11-27T14:40..2026-11-27T19:40)
- 01:07 台灣：角色頁補查 174/174；11-27T17:04 used 8.50M / 30M；11-27T17:03 window used 9.72M / 16.4M (window 2026-11-27T14:40..2026-11-27T19:40)
- 01:1x 台灣：角色頁補查 174/174 完成（4622 條，79% 正確）。重建網站；預覽 v11/v12；site-wiki 940d77f；data 同步、HANDOFF 更新基準。每小時檢查排程停用。週重置後用 ~8.5M。
- 12/21 21:2x 台灣：使用者下令轉錄第4卷 p176–228 魔女圖鑑（WITCH/UWASA），每段 5～10 頁、做完一段停下等使用者說繼續（Duet 額度限制）。第一段 p176–185（印刷頁碼 174–183，10 頁）完成：轉錄 work/plan/witch_ref/v4w1.jsonl（vol、page、printed、name、原案／監修、四行詩逐字、同名魔女化身），每頁原解析度裁切核對過；新專題 content/articles/witch-archive.json（cat systems o 29「設定資料集的魔女圖鑑」，出處 {{src:設定資料集 4巻 pNNN|…}}，網站只放改述＋短引文）。十個魔女名都和既有魔女化身之「姿」同名，頁面沒寫關係，文中只寫同名、關聯放推測框。角色頁未改（打算全部轉完後再決定要不要在角色頁加連結）。check_page OK；site-wiki 建置 0 錯誤；預覽 Artifact 未重發。下一段從 p186 開始。
- 12/21 21:2x 台灣：魔女圖鑑第二段 p186–195 完成（v4w2.jsonl；p186–194 九個魔女都和角色專頁組的魔女化身同名，角色確定；p195 落書きの魔女是說明文格式、無同名魔女化身）。灯花／ねむ查核：魔女化身頁、設定稿、魔女圖鑑 p188–189 都對得上，沒有對調。專題改寫為「魔女化後形態」，依據 4巻 p244 訪談「ドッペルは半魔女であり」；c3011 佳子魔女化身歸屬改為確定（p244 草稿「かこ」）。設定集全 1112 頁已 tesseract OCR 到 /home/claude/ocr（只作定位用）。
- 魔女圖鑑第三段 p196–205 完成（v4w3.jsonl；說明文格式的魔女與手下，無同名魔女化身）。專題加第二條依據：1巻 p028 菲莉希亞魔女化身設定稿「ドッペル（半魔女）」。
- 魔女圖鑑第四段 p206–215 完成（v4w4.jsonl）。p215 肉焼きの魔女與條目 e-witch-hosaki-meat-grilling 只標相關、不斷定同一。check_page 只剩日文名「魔女168号」的号字誤報。
- 魔女圖鑑第五段 p216–228 完成（v4w5.jsonl），圖鑑全部轉完。新發現：p219 ヨダカの魔女＝黒江（逃避のドッペル，性質同為逃避）、p225 破船の魔女＝ガンヒルト（離間のドッペル；條目 e-witch-gunhild 補上名字）。p217 下段鏡の魔女（株分け個體）上方摘句印成「象徴の魔女。その性質は啓示。」（設定集排版錯置，照錄）。21 個角色頁的「設定資料集中的魔女化身」小節末各加一句同名魔女；e-witch-mirrors／symbol／la-reine 加「設定資料集的記載」小節（內容與劇情一致，補上 ∞ 之力、外殼本體等新資訊）。建置 0 錯誤。下一步：角色介紹頁 PROFILE（學校、出身、年齡、身高、武器、能力、寶石位置）與百科資訊欄核對。
- 角色 PROFILE 核對第一段：設定集第1卷 32 位（work/plan/profile_ref/v1.tsv，逐格放大判讀）。各角色頁資訊欄加「設定集檔案」列（學校、出身、年齡、身高、武器、能力、寶石位置，標遊戲外資料）。與劇本不一致處：c1011 楓能力（設定集「一時消去」vs 劇本操縱植物）、c3011 佳子（出身新西區 vs 劇本家住參京區一帶）、c1009 玲奈武器（三叉戟 vs 頁面寫長槍），兩說並存不改劇本敘述。工具 /home/claude/addprof.py（容器內）。
- 角色 PROFILE 第二段：第1卷 p198＋第2卷 30 位（v2.tsv）。差異註記：灯花年齡（設定集11歲小5 vs 活動自述12歲）、ゆま（設定集11歲小5、130cm vs 劇中鶴乃估計小一二）、みたま武器（手套 vs 頁面寫布）。いろはちゃん、フェリシアちゃん的出身欄是「生息地：マギア☆レポート」。跳過：いろは・やちよ決戦ver.、環いろは水着ver.、天音姉妹水着ver.（無獨立頁）。
- 角色 PROFILE 第三段：第3卷前 40 位（v3a.tsv，p014–186）。差異註記：ちはる能力（御用 vs 嗅出惡意）、ちか武器（斧 vs 旭說魚叉）、はぐむ武器（ファルシオン vs 頁面寫大劍）、月出里能力（魔力調整 vs 切換感情）；設定集印刷怪處照錄：ひかる「13歳（中2）」、栗栖「16歳（高2）」。
- 角色 PROFILE 第四段：第3卷 p194 伊並滿＋第4卷 12 位（v4.tsv，歷史組、織莉子Final、昴かずみ、美琴椿、レナちゃん）。差異：露武器（太刀 vs 劇本薙刀）。全部 PROFILE 共 116 頁角色檔案已加；未加的是沒有獨立頁的組合／換裝版（いろは・やちよ決戦ver.、いろは水着ver.、天音姉妹水着ver.）。所有「設定集檔案」列格式：學校；出身；年齡；身高；武器；能力；寶石位置（遊戲外資料）＋差異註記＋src。
- 設定集第1卷 WITCH/UWASA p204–227 轉錄（work/plan/witch_ref/v1w.jsonl，25 條含 COMMENT）。補進 e-witch-sandbox、e-uwasa-zekkou-rule（圖鑑分為絶交階段／絶交南京錠）、e-uwasa-kuchiyose-shrine（マチビト馬／口寄せ絵馬）、e-uwasa-misery-water（ミザリーリュトン／オウル）、e-uwasa-name-less-ai（＋名無しメール）的「設定資料集的記載」小節；鏡之魔女、象徵之魔女補手下。專題 witch-archive 加「第1卷的魔女與謠」。與劇本無衝突。下一步候選：第2卷 UWASA p259–288、第3卷 KIMOCHI p285–300、第4卷訪談 p229–252。
- 設定集第2卷 WITCH/UWASA p258–287 轉錄（v2w.jsonl，31 條）。補「設定資料集的記載」：e-uwasa-memory-museum（記憶キュレーター／スタッフ）、e-uwasa-chelation-land、e-uwasa-seijo、e-witch-walpurgisnacht（正式名舞台装置の魔女、手下アオハナ／アカハナ）、e-witch-sweets、e-witch-embryo-eve（幸福な魔女／幸福の魔女＝半魔女、燕子手下；頁面沒寫 Eve 名字但描述一一相合）。entities 補 e-witch-rose-garden、e-witch-happiness 的 short。專題加第2卷一節。
- 設定集第3卷 KIMOCHI/UWASA p288–300 轉錄（v3k.jsonl，13 條）。e-kimochi 加「設定資料集的八隻心魔」（名稱／方位／主調表，與劇中各隻的對應標推測）；e-koneko-no-gorogoro 加 ゴロゴロ／ピグルス／モウタロウ 三謠；entities 補 e-uwasa-nozokimi-jokamachi。
- 12/21 21:3x 台灣：使用者 Duet 額度將盡，指示收尾停手。預覽 Artifact 未重發（需要時重建並分兩次 publish）。
- **下一步（未做）**：第3卷 UWASA 其餘零散頁（p223、p240、p269）、第4卷 INTERVIEW p229–252（只用過 p244 的「ドッペルは半魔女」與佳子草稿）、各卷設定稿 COMMENT（角色頁魔女化身設計備註）、STORY LINE 章節摘要與劇情頁對照。工具：/home/claude/ocr 全 1112 頁 tesseract（容器內，回收後要重跑），addprof.py、cmp.py 在 /home/claude（未入庫）。
- 12/22 00:4x 台灣：使用者 21:33 排定 00:35 續做。第4卷訪談 p240–243（印刷 238–241，蒼樹うめ）讀完，16 個角色頁「考據筆記」末加「### 人設原案的回顧」（いろは初期短劍／垂眼、やちよ初期斧、鶴乃扇→中華風、さな盾、フェリシア矮人、灯花不知會成敵方、アリナ初期鞭、レナ初期吉他→三叉戟配色、ももこ大劍、かえで杖、ねむ魔導書、うい由 f4samurai 打底、かごめ曼德拉草／アルちゃん、なゆた芭蕉扇／天女、なぎさ Live2D、まばゆ設定最多）。下一段：p230–234 製作人座談、p235–239 劇本組、p244–246 イヌカレー、p247–249。
- 12/22 01:0x 台灣：第4卷訪談 p244–246（劇團イヌカレー）＋p232（製作人座談一段）。doppel 專題 what-witch 加「製作方怎麼說」（半魔女、ドッペルゲンガー語源、小圓組一體型／分離型、まどか＝魔法少女の魔女）；other-worlds 加動畫路線差異（遊戲彩羽消失世界得救／動畫世界受損彩羽存活、動畫魔女化身奪人格）；uwasa-rules 加初期「絶交階段の魔物」、謠命名兩說（佐藤 p232 說イヌカレー命名 vs イヌカレー p246 說 f4samurai 命名）；kimochi 加設計由 f4samurai。p245 鼓舞／集家／ワーテン的ドッペル草稿未用。
- 12/22 01:2x 台灣：第4卷訪談 p235–239（f4samurai 劇本組 森・葭本）。kamihama-city（神戶＋橫濱、北山南海、人數推算）、kamihama-east-west（各區特色、東西原只作背景）、part2-factions（各勢力定位、新瑪吉斯被殺描寫）、scene0（下倉バイオ執筆範圍）、mirrors（結局與鏡之魔女一開始就定）、uwasa-legends（照都市傳說做、規則中途亂掉）加「製作方怎麼說」；c1601 ∞いろは（三位一體）、c1008 アリナ、c1041 リヴィア 考據筆記補一句。
- 12/22 01:3x 台灣：第4卷 p231 製作人座談：auto-purification（三人各奪丘比能力是讀劇本後期定的）、why-kamihama-saves（「不會變魔女的城市」與焰／彩羽兩軸初期就定）加「製作方怎麼說」。p247 起是 PAPA（マギレポ作者）訪談。
- 12/22 01:4x 台灣：p247–248 PAPA 訪談：c1201 考據筆記加「作者怎麼說」（最成長的是いろはちゃん、〈神濱稀有度之星〉起因）。收尾。
- **下一步（未做）**：第4卷 p249（PAPA 訪談末頁）、p250–252 未看；p233–234 製作人座談（まばゆ台詞量、配音、アニメ化等，多為製作花絮）只看過 p231–232；p245 鼓舞／集家／ワーテン的ドッペル草稿註記未用；各卷設定稿 COMMENT（角色頁魔女化身設計備註）；STORY LINE 章節摘要與劇情頁對照；第3卷 UWASA 零散頁 p223／p240／p269。腳本在 /home/claude/w4（容器內，未入庫）：push.sh（同步 site 建置、雙分支推送）。
