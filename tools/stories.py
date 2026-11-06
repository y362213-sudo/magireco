#!/usr/bin/env python3
"""Build content/stories.json (story index) and work/agg/scene2story.json from corpus units + reader unit summaries."""
import json, os, re, sys, collections
import opencc
S2T = opencc.OpenCC('s2t')
def fixname(t):
    return S2T.convert(t).replace('裏', '里').replace('鬱美', '郁美')
C = '/home/user/corpus_dd'
AGG = '/home/user/work/agg'
OUT = os.environ.get('MJK_CONTENT', '/home/user/magireco/site/content')
os.makedirs(OUT, exist_ok=True)
CATS = ['main_story', 'Scene0主线', 'Scene0支线', 'character_story', 'costume_story', 'event_story', 'mirror_story', 'login_story']
PREFIX = {'main_story': 'ms', 'Scene0主线': 'z0m', 'Scene0支线': 'z0s', 'character_story': 'cs', 'costume_story': 'co', 'event_story': 'ev', 'mirror_story': 'mr', 'login_story': 'lg'}

def numkey(s):
    return [int(t) if t.isdigit() else t for t in re.split(r'(\d+)', s)]

units = []  # (cat, unitname, sid, scenes)
scene2story = {}
for cat in CATS:
    files = sorted(os.listdir(f'{C}/{cat}'), key=numkey)
    for i, f in enumerate(files):
        u = f[:-4]
        m = re.match(r'^(\d+(?:-\d+)?)', u)
        code = m.group(1) if m else f'{i}'
        sid = PREFIX[cat] + re.sub(r'[^0-9A-Za-z]', '', code if m else str(i))
        if cat.startswith('Scene0'):
            sid = PREFIX[cat] + str(i)
        txt = open(f'{C}/{cat}/{f}', encoding='utf-8').read()
        scenes = re.findall(r'^## (\d{6})', txt, flags=re.M)
        for sc in scenes:
            scene2story.setdefault(sc, sid)
        units.append({'cat': cat, 'unit': u, 'id': sid, 'code': code, 'chars': len(txt)})
json.dump(scene2story, open(f'{AGG}/scene2story.json', 'w'), ensure_ascii=False)

# reader summaries
summ = collections.defaultdict(list)
meta = {}
CHUNKCAT = {c['id']: c['cat'] for c in json.load(open('/home/user/chunks/_index.json', encoding='utf-8'))}
by_code = collections.defaultdict(list)
for u in units:
    by_code[(u['cat'], u['code'])].append(u)
def match_unit(name, chunk):
    cat = name.split(' / ')[0].strip() if ' / ' in name else CHUNKCAT.get(chunk, '')
    base = re.sub(r'（第\d+/\d+段）$', '', name.split(' / ')[-1]).strip()
    m = re.match(r'^(\d+(?:-\d+)?)', base)
    if m and cat in CATS:
        c = by_code.get((cat, m.group(1)), [])
        if len(c) == 1:
            return c[0]
    for u in units:
        if (not cat or u['cat'] == cat) and u['unit'] == base:
            return u
    for u in units:
        if (not cat or u['cat'] == cat) and (u['unit'] == base or base.startswith(u['unit']) or u['unit'].startswith(base[:12])):
            return u
    return None
if os.path.exists(f'{AGG}/units.json'):
    for r in json.load(open(f'{AGG}/units.json', encoding='utf-8')):
        name = r.get('unit', '')
        best = match_unit(name, r.get('chunk', ''))
        if not best:
            continue
        part = re.search(r'第(\d+)/(\d+)段', name)
        summ[best['id']].append((int(part.group(1)) if part else 0, r.get('summary', ''), r.get('when', ''), r.get('canon', ''), r.get('reveals', [])))

def title_of(u):
    cat, name = u['cat'], u['unit']
    if cat == 'main_story':
        t = re.sub(r'^\d+(-\d+)? - ', '', name)
        t = t.replace('支线剧情(AS)', 'Another Story').replace('第II部', '第二部').replace('第I部', '第一部')
        t = t.replace(' - 集結の百禍編', '').replace('Puella Historia篇 - ', 'Puella Historia 篇・').replace('現代神浜編', '現代神濱篇')
        t = re.sub(r'第(\d+)章', lambda m: '第' + '零一二三四五六七八九十'[int(m.group(1))] + '章' if int(m.group(1)) <= 10 else '第十' + '零一二三四五六七八九'[int(m.group(1))-10] + '章', t)
        return fixname(t)
    if cat in ('character_story', 'costume_story'):
        m = re.match(r'\d+ - (.*)（[^（]*(（[^）]*）)?）$', name)
        nm = fixname(m.group(1)) if m else fixname(name)
        return nm + ('・角色劇情' if cat == 'character_story' else '・服裝劇情')
    if cat.startswith('Scene0'):
        return fixname('Scene0 ' + ('主線' if '主' in cat else '支線') + ' ' + name.replace('film', 'Film '))
    return fixname(re.sub(r'^\d+ ?- ?', '', name))

GROUPS = [
    ('main1', '主線 第一部', lambda u: u['cat'] == 'main_story' and re.match(r'^(0000|101\d|1020)', u['code'])),
    ('main2', '主線 第二部 集結的百禍篇', lambda u: u['cat'] == 'main_story' and re.match(r'^(102[1-9]|103[0-3])', u['code'])),
    ('ph', '主線 Puella Historia 篇', lambda u: u['cat'] == 'main_story' and re.match(r'^(1034|104\d)', u['code'])),
    ('as', 'Another Story（支線）', lambda u: u['cat'] == 'main_story' and u['code'].startswith('20')),
    ('scene0', 'Scene0', lambda u: u['cat'].startswith('Scene0')),
    ('char', '角色劇情', lambda u: u['cat'] == 'character_story'),
    ('costume', '服裝劇情', lambda u: u['cat'] == 'costume_story'),
    ('event', '活動劇情', lambda u: u['cat'] == 'event_story'),
    ('mirror', '鏡界劇情', lambda u: u['cat'] == 'mirror_story'),
    ('login', '登入劇情', lambda u: u['cat'] == 'login_story'),
]
CANON = {'main': 'main', 'side': 'side', 'character': 'character', 'event': 'event', 'event_gag': 'gag', 'crossover': 'crossover', 'ifstory': 'if', 'login': 'event', 'mirror': 'event'}
out = {'intro': '', 'groups': []}
for gid, gt, pred in GROUPS:
    items = []
    for u in units:
        if not pred(u):
            continue
        parts = sorted(summ.get(u['id'], []))
        if not parts:
            md = '（這個單元沒有可摘要的劇情文字，或尚未整理。）'
            when, canon, rev = '', '', []
        else:
            md = '\n\n'.join(p[1] for p in parts if p[1])
            when = parts[0][2]
            canon = CANON.get(parts[0][3], parts[0][3])
            rev = [x for p in parts for x in (p[4] or [])]
        if rev:
            md += '\n\n### 這個單元揭露的設定\n\n' + '\n'.join(f'- {x}' for x in rev)
        code = u['code']
        items.append({'id': u['id'], 'codes': [code], 't': title_of(u), 'w': when[:140], 'c': canon, 'md': md, 'who': []})
    out['groups'].append({'id': gid, 't': gt, 'items': items})
json.dump(out, open(f'{OUT}/stories.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print('units', len(units), 'with summary', sum(1 for u in units if summ.get(u['id'])), 'scenes', len(scene2story))
