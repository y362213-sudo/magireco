#!/usr/bin/env python3
"""Apply work/fmt/out_*.json to page info rows and content/magic.json. Only rows whose current value still equals the batch original are changed."""
import json, glob
W = '/home/user/work'
orig = {}
for f in glob.glob(f'{W}/fmt/batch_*.json'):
    for r in json.load(open(f, encoding='utf-8')): orig[r['id']] = r['value']
new = {}
for f in sorted(glob.glob(f'{W}/fmt/out_*.json')): new.update(json.load(open(f, encoding='utf-8')))
pages = {}; magic = json.load(open(f'{W}/content/magic.json', encoding='utf-8')); ok = skip = 0
for k, v in new.items():
    parts = k.split('|')
    if parts[0] == 'magic':
        i, fld = int(parts[1]), parts[2]
        if magic['rows'][i][fld] != orig.get(k): skip += 1; continue
        magic['rows'][i][fld] = v; ok += 1
    else:
        pid, i = parts[0], int(parts[1])
        p = pages.setdefault(pid, json.load(open(f'{W}/content/pages/{pid}.json', encoding='utf-8')))
        if p['info'][i][1] != orig.get(k): skip += 1; continue
        p['info'][i][1] = v; ok += 1
for pid, p in pages.items(): json.dump(p, open(f'{W}/content/pages/{pid}.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump(magic, open(f'{W}/content/magic.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(f'applied={ok} skipped(changed since batch)={skip} pages={len(pages)}')
