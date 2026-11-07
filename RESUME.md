# 魔紀考據錄：中間資料與續跑說明

> 接手的工作階段請先讀 **`HANDOFF.md`**：使用者需求、設計決定、目前進度與接下來每一步都在那裡。本文件只講環境還原與補跑筆記的操作。

這個分支存放網站（`site-wiki` 分支）背後的中間資料，讓新的工作階段不必重讀全部劇本。

## 內容
- `corpus/`：從 `main` 分支的 RAR 分卷解出的遊戲劇本，已轉成純文字（`說話者：台詞`），重播活動的重複場景已去除。子資料夾依劇情類別分。
- `notes/cXXX.json`：第一輪閱讀筆記，一塊一份（共 186 塊）。格式見 `work/READER_SPEC.md`。
- `work/chunks_index.json`：分塊清單（id、類別、收錄單元、字數）。
- `work/*.md`：寫作規格（`STYLE.md` 文風總則、`SPEC_*.md` 各類頁面規格）。
- `work/roster.*`、`work/char_registry.json`：角色對照表與角色登錄（分組、主題色、別名、哪些變體有獨立頁）。
- `tools/`：處理程式。
  - `extract.py`：從原始 JSON 抽出對話（需要先解壓 RAR，路徑見檔頭）
  - `dedupe.py`：去重 → corpus
  - `chunk.py`：切塊（輸出確定性的 c000–c185；只要 corpus 不變，id 就不變）
  - `aggregate.py keys|digest`：彙整筆記
  - `stories.py`：產生劇情索引
  - `automap.py`：key 初步歸併
  - `shoot.js`：Playwright 截圖檢查

## 從頭還原工作環境
```bash
git clone https://github.com/y362213-sudo/magireco && cd magireco
git fetch origin data site-wiki
git worktree add ../data-wt origin/data
mkdir -p /home/user/corpus_dd /home/user/notes /home/user/chunks /home/user/work /home/user/tools
cp -r ../data-wt/corpus/. /home/user/corpus_dd/
cp ../data-wt/notes/*.json /home/user/notes/
cp ../data-wt/tools/* /home/user/tools/
cp ../data-wt/work/* /home/user/work/ && cp /home/user/work/char_registry.json /home/user/work/agg/ 2>/dev/null || (mkdir -p /home/user/work/agg && cp /home/user/work/char_registry.json /home/user/work/agg/)
python3 /home/user/tools/chunk.py   # 重建 /home/user/chunks/c000.txt…c185.txt
pip install opencc markdown
# 歸併與撰寫階段的資料
mkdir -p /home/user/work/content /home/user/work/facts /home/user/work/facts_split
cp -r ../data-wt/work/agg/. /home/user/work/agg/
cp -r ../data-wt/work/facts/. /home/user/work/facts/
cp -r ../data-wt/work/facts_split/. /home/user/work/facts_split/
cp -r ../data-wt/work/plan /home/user/work/
cp -r ../data-wt/content/. /home/user/work/content/
```
（`git clone` 的網址換成倉庫目前所在的帳號。撰寫階段的續跑方式見 HANDOFF.md 2.5 節。）

## 補跑缺少的閱讀筆記
找出 `notes/` 裡缺的或 JSON 不合法的分塊（也可以直接跑 `python3 tools/check_notes.py`，它還會標出事實數過少的筆記）：
```bash
python3 -c "
import json,os
ids=[c['id'] for c in json.load(open('/home/user/chunks/_index.json'))]
miss=[]
for i in ids:
    p=f'/home/user/notes/{i}.json'
    try: json.load(open(p))
    except Exception: miss.append(i)
print(len(miss), miss)"
```
每個缺的分塊交給一位代理人，提示詞：
> 請先讀 /home/user/work/READER_SPEC.md，並嚴格照它執行。你負責的分塊檔案是 /home/user/chunks/<id>.txt，把筆記寫到 /home/user/notes/<id>.json。角色對照表在 /home/user/work/roster.tsv。要完整讀完整個分塊（分多次 Read，直到最後一行），寫完要用 python3 驗證 JSON 合法。最後只回一行狀態。

## 之後的階段
1. `python3 tools/aggregate.py keys` → `python3 tools/automap.py` → 依 `work/SPEC_REGISTRY.md` 歸併非角色條目
2. `python3 tools/aggregate.py digest` → 每個條目一份事實彙整 `/home/user/work/facts/<id>.md`
3. 依 `SPEC_CHAR.md`、`SPEC_ENTITY.md`、`SPEC_ARTICLE.md`、`SPEC_TIMELINE.md`、`SPEC_POWER.md` 撰寫內容到 `site/content/`
4. `python3 site/build.py` 建置網站到 `site/dist/`

## 目前進度

已完成 **186/186** 塊閱讀筆記（2026-11-06），合計約 6.3 萬條事實。`python3 tools/check_notes.py` 全數通過（沒有缺塊、不合法或過薄的筆記）。

條目歸併與事實彙整也已完成（2026-11-06）：`work/agg/keymap.json`、`content/entities.json`、`work/facts/*.md`。還原時把 `work/agg/`、`work/facts/` 複製回 `/home/user/work/`，`content/` 複製到 `/home/user/work/content/`。下一步是撰寫（HANDOFF 6.3）。
