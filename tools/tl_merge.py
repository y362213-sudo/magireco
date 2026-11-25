#!/usr/bin/env python3
"""Merge content/timeline/<part>.json into content/timeline.json (site schema: intro, eras[{id,t,r,md}], ev[{e,w,md,c,src,who,k}])."""
import json, os
D = '/home/user/work/content/timeline'
ORDER = [('history', ['history']), ('pre_story', ['pre_story_a', 'pre_story_b']), ('part1', ['part1']), ('part2', ['part2_a', 'part2_b']),
         ('event', ['event_a', 'event_b']), ('other_world', ['other_world']), ('scene0', ['scene0'])]
L = lambda n: json.load(open(f'{D}/{n}.json', encoding='utf-8'))
unk = L('unknown')
eras, ev = [], []
for era, parts in ORDER:
    fs = [L(p) for p in parts]
    head = fs[0]
    mdx = '\n\n'.join(f['md'] for f in fs if f.get('md'))
    eras.append({'id': era, 't': head['t'], 'r': head.get('r', ''), 'md': mdx})
    rows = []
    for i, f in enumerate(fs):
        for j, e in enumerate(f['ev']):
            rows.append((e['k'], i, j, e))
    for j, e in enumerate(unk['ev']):
        if e.get('e') == era: rows.append((e['k'], 9, j, e))
    rows.sort(key=lambda r: (r[0], r[1], r[2]))
    for *_, e in rows:
        x = {k: e[k] for k in ('w', 'md', 'c', 'src', 'who') if k in e}; x['e'] = era; ev.append(x)
misc = [e for e in unk['ev'] if e.get('e') not in {o[0] for o in ORDER}]
if misc:
    eras.append({'id': 'misc', 't': '時間不明的事件', 'r': '無法判斷時代', 'md': ''})
    for e in misc:
        x = {k: e[k] for k in ('w', 'md', 'c', 'src', 'who') if k in e}; x['e'] = 'misc'; ev.append(x)
intro = json.load(open(f'{D}/intro.json', encoding='utf-8'))['intro'] if os.path.exists(f'{D}/intro.json') else ''
json.dump({'intro': intro, 'eras': eras, 'ev': ev}, open('/home/user/work/content/timeline.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
from collections import Counter
print('eras', [(e['id'], c) for e, c in zip(eras, [Counter(x['e'] for x in ev)[e['id']] for e in eras])], 'total', len(ev), 'intro chars', len(intro))
