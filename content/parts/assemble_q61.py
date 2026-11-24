#!/usr/bin/env python3
"""Assemble an entity page JSON from content/parts/<id>.all.md.
Format:
@@tag 一句話
@@alias 別名：…
@@info 鍵 | 值
@@rel to | ty | md
@@sec id | 標題
(markdown body until next @@ line)
"""
import json, sys
pid = sys.argv[1]
src = f'/home/user/work/content/parts/{pid}.all.md'
page = {'id': pid, 'tag': '', 'alias': '', 'info': [], 'secs': [], 'rel': []}
cur = None
for line in open(src, encoding='utf-8').read().split('\n'):
    if line.startswith('@@'):
        if cur is not None:
            cur['md'] = '\n'.join(cur['md']).strip()
            cur = None
        kind, _, rest = line[2:].partition(' ')
        if kind == 'tag': page['tag'] = rest.strip()
        elif kind == 'alias': page['alias'] = rest.strip()
        elif kind == 'info':
            k, _, v = rest.partition(' | '); page['info'].append([k.strip(), v.strip()])
        elif kind == 'rel':
            a = [x.strip() for x in rest.split(' | ', 2)]
            page['rel'].append({'to': a[0], 'ty': a[1], 'md': a[2]})
        elif kind == 'sec':
            i, _, t = rest.partition(' | ')
            cur = {'id': i.strip(), 't': t.strip(), 'md': []}
            page['secs'].append(cur)
        continue
    if cur is not None:
        cur['md'].append(line)
if cur is not None and isinstance(cur['md'], list):
    cur['md'] = '\n'.join(cur['md']).strip()
out = f'/home/user/work/content/pages/{pid}.json'
json.dump(page, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out)
