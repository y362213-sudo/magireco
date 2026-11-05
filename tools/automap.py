#!/usr/bin/env python3
"""First-pass key normalization: map x: keys that are obviously roster characters to c-ids; cluster x: keys by normalized jp."""
import json, re, collections
AGG = '/home/user/work/agg'
roster = json.load(open('/home/user/work/roster.json', encoding='utf-8'))
def nz(s):
    s = re.sub(r'[\s　・･·=＝「」『』（）()〈〉【】“”"\'’]', '', s or '')
    return s.replace('キュウべえ', 'キュゥべえ').replace('キュゥべぇ', 'キュゥべえ')
name2id = {}
given = collections.Counter()
for r in roster:
    jp = r['jp']
    if '（' in jp or 'ver' in jp:
        continue
    name2id[nz(jp)] = 'c' + r['id']
    name2id[nz(r['zh'])] = 'c' + r['id']
    parts = jp.split(' ')
    if len(parts) == 2:
        given[parts[1]] += 1
for r in roster:
    jp = r['jp']
    if '（' in jp or 'ver' in jp: continue
    parts = jp.split(' ')
    if len(parts) == 2 and given[parts[1]] == 1:
        name2id.setdefault(nz(parts[1]), 'c' + r['id'])
rows = []
with open(f'{AGG}/keys.tsv', encoding='utf-8') as f:
    head = f.readline().rstrip('\n').split('\t')
    for line in f:
        rows.append(dict(zip(head, line.rstrip('\n').split('\t'))))
kmap = {}
clusters = collections.defaultdict(list)
for r in rows:
    k = r['key']
    if re.fullmatch(r'c\d{4}', k):
        continue
    body = k[2:] if k.startswith('x:') else k
    n = nz(body)
    if n in name2id:
        kmap[k] = name2id[n]; continue
    jps = [nz(x) for x in r['jp'].split('/') if x]
    hit = next((name2id[j] for j in jps if j in name2id), None)
    if hit and r['kind'].split('/')[0] in ('character', 'npc', ''):
        kmap[k] = hit; continue
    clusters[n].append(k)
json.dump(kmap, open(f'{AGG}/automap.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
multi = {n: ks for n, ks in clusters.items() if len(ks) > 1}
print('auto-mapped to roster:', len(kmap), '| x clusters:', len(clusters), '| multi-key clusters:', len(multi))
