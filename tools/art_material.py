#!/usr/bin/env python3
"""Build per-article material files from articles_plan.json.
Usage: art_material.py [slug ...]   (default: all)  -> /home/user/work/plan/art_src/<slug>.md
Contents: plan entry (scope etc.), all mechanics_raw lines whose topic is in the article's topics,
and the paths of fact digests for its entities."""
import json, os, sys
W = '/home/user/work'
plan = json.load(open(f'{W}/plan/articles_plan.json', encoding='utf-8'))
mech = [json.loads(l) for l in open(f'{W}/agg/mechanics_raw.jsonl', encoding='utf-8')]
os.makedirs(f'{W}/plan/art_src', exist_ok=True)
want = set(sys.argv[1:])
for a in plan['articles']:
    if want and a['slug'] not in want: continue
    tp = set(a.get('topics', []))
    rows = [m for m in mech if m.get('topic') in tp]
    rows.sort(key=lambda m: m.get('chunk', ''))
    L = [f"# 專題素材：{a['t']}（slug {a['slug']}，cat {a['cat']}，o {a['o']}）", '',
         f"一句話：{a['s']}", f"預估字數：{a.get('size','')}", '', '## 範圍（scope，硬邊界）', a['scope'], '',
         '## 關鍵劇情單元', *[f'- {u}' for u in a.get('units', [])], '',
         '## 相關條目與角色的事實彙整（需要時 Read 或 Grep）']
    for e in a.get('entities', []):
        p = f'{W}/facts/{e}.md'
        L.append(f'- {e}：{p}' + ('' if os.path.exists(p) else '（無彙整檔）'))
    L += ['', f'## 設定筆記（mechanics_raw 中 topic 屬於本篇 topics 的 {len(rows)} 條，依分塊排序）',
          '格式：[分塊] 〔topic〕 內容｜出處｜日文引文', '']
    for m in rows:
        L.append(f"- [{m.get('chunk')}] 〔{m.get('topic')}〕 {m.get('text')}｜{m.get('src','')}｜{m.get('quote','')}")
    L += ['', '## 本篇 topics 原文（用同義詞再 grep mechanics_raw.jsonl 的 text 欄補漏）', '、'.join(a.get('topics', []))]
    open(f"{W}/plan/art_src/{a['slug']}.md", 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    print(a['slug'], len(rows))
