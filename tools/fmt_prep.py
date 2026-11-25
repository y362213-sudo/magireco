#!/usr/bin/env python3
"""Collect info rows (and magic.json rows) that need format unification into batches work/fmt/batch_NN.json."""
import json, glob, re, os
W = '/home/user/work'
KANA = re.compile(r'[぀-ヿ]')
def bare(t):
    t = re.sub(r'\{\{src:[^}]*\}\}', '', t)
    t = re.sub(r'\[\[[^\]]*\]\]', '', t)
    t = re.sub(r'（[^（）]*）', '', t)  # 已是「譯名（日文）」的括號
    return t
rows = []
for f in sorted(glob.glob(f'{W}/content/pages/*.json')):
    p = json.load(open(f, encoding='utf-8'))
    for i, (k, v) in enumerate(p.get('info', [])):
        if k in ('日文名', '日文'): continue
        need = KANA.search(bare(v)) or any(len(re.findall(r'[\u3040-\u309f]', x)) >= 6 for x in re.findall(r'（([^（）]*)）', re.sub(r'\{\{src:[^}]*\}\}', '', v))) or (p['id'].startswith('c') and k in ('願望', '固有魔法') and KANA.search(v.split('{{')[0]))
        if need: rows.append({'id': f"{p['id']}|{i}", 'page': p['id'], 'key': k, 'value': v})
m = json.load(open(f'{W}/content/magic.json', encoding='utf-8'))
for i, r in enumerate(m['rows']):
    for k in ('w', 'm'):
        if KANA.search(re.sub(r'\{\{src:[^}]*\}\}', '', r.get(k, ''))):
            rows.append({'id': f"magic|{i}|{k}", 'page': r['id'], 'key': '願望' if k == 'w' else '固有魔法', 'value': r[k]})
N = 140
for b in range(0, len(rows), N):
    json.dump(rows[b:b+N], open(f'{W}/fmt/batch_{b//N:02d}.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print('rows', len(rows), 'batches', (len(rows)+N-1)//N, 'magic rows', sum(1 for r in rows if r['id'].startswith('magic')))
