import json, glob
ENT = json.load(open('/home/user/work/content/entities.json', encoding='utf-8'))
ids = {e['id'] for e in ENT}
ev = []
for n in range(1, 7):
    ev += json.load(open(f'/home/user/work/content/timeline/_parts/part2_a.{n}.json', encoding='utf-8'))
ev.sort(key=lambda x: x['k'])
drop = set()
for x in ev:
    keep = []
    for w in x['who']:
        if w in ids and w not in keep: keep.append(w)
        elif w not in ids: drop.add(w)
    x['who'] = keep
print('dropped who ids:', drop)
md = open('/home/user/work/plan/timeline/_w2a/intro.md', encoding='utf-8').read().strip()
out = {'era': 'part2', 't': '第二部：集結的百禍',
       'r': '主線第二部〈集結的百禍篇〉序章至第12章・依各章天數推算約一個半月到兩個月（另收錄同期的 Another Story 第二部第1至4章）',
       'md': md, 'ev': ev}
json.dump(out, open('/home/user/work/content/timeline/part2_a.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(ev))
