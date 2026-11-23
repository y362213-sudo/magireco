#!/usr/bin/env python3
"""Lint a content page JSON (character / entity page, or a part file).
Usage: check_page.py <path.json> [--part]
Reports: JSON validity, missing fields/sections, unresolved [[links]], {{src}} without a known 6-digit scene,
simplified-Chinese characters, banned phrasings, HTML, length."""
import json, re, sys, os
import opencc
S2T = opencc.OpenCC('s2t')
ENT = json.load(open('/home/user/work/content/entities.json', encoding='utf-8'))
S2S = json.load(open('/home/user/work/agg/scene2story.json', encoding='utf-8'))
ALIAS = set()
for e in ENT:
    ALIAS.add(e['id'])
    for n in [e['name'], e.get('jp', '')] + e.get('aliases', []) + e.get('keys', []):
        if n: ALIAS.add(n.strip()); ALIAS.add(n.replace(' ', '').replace('　', ''))
# characters that s2t maps elsewhere but are normal in Traditional Chinese (one-to-many cases)
DUAL = set('吃里郁伙准才床布游蒙干后台系面范只冲志制划凄咸卷采松沈周余朴折托姜斗谷丑表板征致注回向胡出千了夸舍克借困据漂秋御乾拼蔑升吊娘咨杰岩奸姹嫺仿彷佣併并欲慾症痴蘇蕓閑閒裏裡着著麼么樑梁峯峰鉤鈎綫線群羣汙污峽灶竈恆恒啟啓為爲眾衆溫温')
CHAR_SECS = ['overview', 'wish', 'magic', 'battle', 'story', 'person', 'details', 'power', 'potential']
BANNED = [(r'——|—', '破折號'), (r'不是[^。！？\n]{1,30}而是', '「不是X而是Y」句式'), (r'值得注意的是', '套話「值得注意的是」'), (r'老實說', '套話「老實說」'),
          (r'<[a-zA-Z/][^>]*>', 'HTML 標籤'), (r'[\U0001F300-\U0001FAFF☀-➿]', '表情符號')]
def texts(p):
    out = [('tag', p.get('tag', '')), ('alias', p.get('alias', ''))]
    out += [(f'info:{r[0]}', r[1]) for r in p.get('info', []) if isinstance(r, list) and len(r) == 2]
    out += [(f"sec:{s.get('id')}", s.get('md', '')) for s in p.get('secs', [])]
    out += [(f"rel:{r.get('to')}", r.get('md', '')) for r in p.get('rel', [])]
    for k in ('intro', 'lede', 'md'):
        if p.get(k): out.append((k, p[k]))
    return out
def strip_jp(t):
    t = re.sub(r'\{\{src:[^}]*\}\}', '', t)
    t = '\n'.join(l for l in t.split('\n') if not l.lstrip().startswith('>'))
    t = re.sub(r'「[^」]*[぀-ヿ][^」]*」', '', t)
    t = re.sub(r'[（(][^）)]*[぀-ヿ][^）)]*[）)]', '', t)
    t = re.sub(r'\[\[[^\]]*\]\]', '', t)
    return t
def main():
    path = sys.argv[1]; part = '--part' in sys.argv
    try:
        p = json.load(open(path, encoding='utf-8'))
    except Exception as e:
        print('ERROR invalid JSON:', e); sys.exit(1)
    issues = []
    if not part:
        for k in ('id', 'tag', 'info', 'secs'):
            if k not in p: issues.append(f'缺少欄位 {k}')
        if re.fullmatch(r'c\d{4}', p.get('id', '')):
            have = {s.get('id') for s in p.get('secs', [])}
            miss = [s for s in CHAR_SECS if s not in have]
            if miss: issues.append(f'角色頁缺少小節：{miss}（素材真的沒有可省略 potential/notes）')
            if 'rel' not in p or not p['rel']: issues.append('rel 是空的')
    unres, nosrc, simp, bad = [], [], [], []
    total = 0
    for where, t in texts(p):
        if not isinstance(t, str): continue
        total += len(t)
        for m in re.finditer(r'\[\[([^\]\|]+?)(?:\|([^\]]+?))?\]\]', t):
            ref = m.group(1).strip()
            if ref not in ALIAS and ref.replace(' ', '').replace('　', '') not in ALIAS: unres.append(ref)
        for m in re.finditer(r'\{\{src:([^}|]*)', t):
            sc = re.findall(r'(?<!\d)(\d{6})(?!\d)', m.group(1))
            if m.group(1).strip().startswith('設定資料集'):
                if not re.match(r'設定資料集 [1-4]巻 p\d{3}', m.group(1).strip()): nosrc.append(m.group(1)[:50])
                continue
            if not any(s in S2S for s in sc): nosrc.append(m.group(1)[:50])
        plain = strip_jp(t)
        conv = S2T.convert(plain)
        if conv != plain:
            diff = [a for a, b in zip(plain, conv) if a != b and a not in DUAL]
            simp += diff
        for rx, label in BANNED:
            for m in re.finditer(rx, plain):
                bad.append(f'{label} @{where}: …{plain[max(0,m.start()-12):m.end()+12]}…')
    for r in p.get('rel', []):
        to = (r.get('to') or '').strip()
        if to and to not in ALIAS: unres.append('rel→' + to)
    if unres: issues.append(f'無法解析的連結 {len(unres)} 個：{sorted(set(unres))[:25]}（請改用 entities.json 裡的 id、日文名或 key）')
    if nosrc: issues.append(f'出處沒有可對應的 6 位場景編號 {len(nosrc)} 個：{nosrc[:8]}')
    if simp: issues.append(f'疑似簡體字 {len(simp)} 個：{"".join(sorted(set(simp)))[:60]}')
    if bad: issues.append(f'文風禁用寫法 {len(bad)} 處：' + ' | '.join(bad[:12]))
    print(f'chars={total} secs={len(p.get("secs", []))} rel={len(p.get("rel", []))}')
    if issues:
        print('ISSUES:'); [print(' -', i) for i in issues]
    else:
        print('OK no issues')
if __name__ == '__main__':
    main()
