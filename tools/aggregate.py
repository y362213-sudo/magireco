#!/usr/bin/env python3
"""Aggregate reader notes.
  keys   -> /home/user/work/agg/keys.tsv   (all entity keys with counts, for normalization)
  digest -> /home/user/work/facts/<id>.md   (per canonical entity, using /home/user/work/agg/keymap.json)
           /home/user/work/agg/units.json, timeline_raw.jsonl, mechanics_raw.jsonl, terms.tsv
"""
import json, os, re, sys, glob, collections
NOTES = '/home/user/notes'
AGG = '/home/user/work/agg'
FACTS = '/home/user/work/facts'
os.makedirs(AGG, exist_ok=True)
IDX = json.load(open('/home/user/chunks/_index.json', encoding='utf-8'))
ORDER = {c['id']: i for i, c in enumerate(IDX)}
ROSTER = {r['id']: r for r in json.load(open('/home/user/work/roster.json', encoding='utf-8'))}

def load_all():
    out = []
    for f in sorted(glob.glob(f'{NOTES}/c*.json'), key=lambda p: ORDER.get(os.path.basename(p)[:-5], 999)):
        try:
            d = json.load(open(f, encoding='utf-8'))
        except Exception as e:
            print('BAD', f, e, file=sys.stderr); continue
        d['chunk'] = os.path.basename(f)[:-5]
        out.append(d)
    return out

def norm_key(k):
    k = (k or '').strip()
    if re.fullmatch(r'c\d{4}', k):
        return k
    if k.startswith('x:'):
        k = 'x:' + k[2:].strip()
    return k

def keys_cmd():
    notes = load_all()
    info = collections.defaultdict(lambda: {'n': 0, 'jp': collections.Counter(), 'zh': collections.Counter(), 'kind': collections.Counter(), 'chunks': set(), 'refs': 0, 'sample': ''})
    for d in notes:
        for e in d.get('entities', []):
            k = norm_key(e.get('key'))
            if not k: continue
            I = info[k]
            I['n'] += len(e.get('facts', []))
            if e.get('name_jp'): I['jp'][e['name_jp']] += 1
            if e.get('name_zh'): I['zh'][e['name_zh']] += 1
            if e.get('kind'): I['kind'][e['kind']] += 1
            I['chunks'].add(d['chunk'])
            if not I['sample'] and e.get('facts'):
                I['sample'] = e['facts'][0].get('text', '')[:80]
        for r in d.get('relations', []):
            for k in (r.get('a'), r.get('b')):
                k = norm_key(k)
                if k: info[k]['refs'] += 1
        for t in d.get('timeline', []):
            for k in t.get('who', []) or []:
                k = norm_key(k)
                if k: info[k]['refs'] += 1
    rows = sorted(info.items(), key=lambda kv: (-(kv[1]['n'] + kv[1]['refs']), kv[0]))
    with open(f'{AGG}/keys.tsv', 'w', encoding='utf-8') as f:
        f.write('key\tfacts\trefs\tchunks\tkind\tjp\tzh\tsample\n')
        for k, I in rows:
            f.write('\t'.join([k, str(I['n']), str(I['refs']), str(len(I['chunks'])), '/'.join(x for x, _ in I['kind'].most_common(2)), '/'.join(x for x, _ in I['jp'].most_common(3)), '/'.join(x for x, _ in I['zh'].most_common(3)), I['sample'].replace('\t', ' ').replace('\n', ' ')]) + '\n')
    print(len(rows), 'keys;', sum(1 for k, I in rows if I['n'] >= 5), 'with >=5 facts;', len(notes), 'notes')

def src_short(s):
    return (s or '').replace('\n', ' ').strip()

def digest_cmd():
    notes = load_all()
    kmap = json.load(open(f'{AGG}/keymap.json', encoding='utf-8'))  # raw key -> canonical id
    def C(k):
        k = norm_key(k)
        return kmap.get(k, k)
    os.makedirs(FACTS, exist_ok=True)
    s2s = json.load(open(f'{AGG}/scene2story.json', encoding='utf-8'))
    apps = collections.defaultdict(collections.Counter)
    def mark_app(k, src):
        for sc in re.findall(r'(?<!\d)(\d{6})(?!\d)', src or ''):
            if sc in s2s:
                apps[k][s2s[sc]] += 1
    facts = collections.defaultdict(list)       # id -> [(order, cat, text, src, quote, conf, canon)]
    rels = collections.defaultdict(list)
    feats = collections.defaultdict(list)
    pots = collections.defaultdict(list)
    tls = collections.defaultdict(list)
    units_of = collections.defaultdict(list)
    units = []
    canon_of_unit = {}
    tl_all, mech_all, terms = [], [], []
    for d in notes:
        ch = d['chunk']
        for u in d.get('units', []):
            canon_of_unit[u.get('unit', '')] = u.get('canon', '')
            units.append({'chunk': ch, **u})
        def canon_for(src):
            for un, cn in canon_of_unit.items():
                if un and src and src.startswith(un[:9]):
                    return cn
            return ''
        for e in d.get('entities', []):
            k = C(e.get('key'))
            if not k: continue
            for fct in e.get('facts', []):
                mark_app(k, fct.get('src', ''))
                facts[k].append((ORDER[ch], fct.get('cat', ''), fct.get('text', ''), src_short(fct.get('src')), fct.get('quote', ''), fct.get('conf', ''), canon_for(fct.get('src', ''))))
            units_of[k].append(ch)
        for r in d.get('relations', []):
            a, b = C(r.get('a')), C(r.get('b'))
            row = (ORDER[ch], a, b, r.get('type', ''), r.get('text', ''), src_short(r.get('src')))
            if a: rels[a].append(row)
            if b and b != a: rels[b].append(row)
        for x in d.get('feats', []):
            k = C(x.get('who'))
            if k: feats[k].append((ORDER[ch], x.get('text', ''), src_short(x.get('src'))))
        for x in d.get('potential', []):
            k = C(x.get('who'))
            if k: pots[k].append((ORDER[ch], x.get('text', ''), src_short(x.get('src'))))
        for x in d.get('timeline', []):
            who = [C(w) for w in (x.get('who') or [])]
            rec = {'chunk': ch, 'o': ORDER[ch], 'when': x.get('when', ''), 'era': x.get('era', ''), 'event': x.get('event', ''), 'who': who, 'src': src_short(x.get('src'))}
            tl_all.append(rec)
            for w in who: tls[w].append(rec)
        for x in d.get('mechanics', []):
            mech_all.append({'chunk': ch, 'topic': x.get('topic', ''), 'text': x.get('text', ''), 'src': src_short(x.get('src')), 'quote': x.get('quote', '')})
        for x in d.get('terms', []):
            terms.append((x.get('jp', ''), x.get('zh', ''), x.get('gloss', ''), ch))
    json.dump(units, open(f'{AGG}/units.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    json.dump({k: [sid for sid, n in c.most_common()] for k, c in apps.items()}, open(f'{AGG}/apps.json', 'w', encoding='utf-8'), ensure_ascii=False)
    with open(f'{AGG}/timeline_raw.jsonl', 'w', encoding='utf-8') as f:
        for r in tl_all: f.write(json.dumps(r, ensure_ascii=False) + '\n')
    with open(f'{AGG}/mechanics_raw.jsonl', 'w', encoding='utf-8') as f:
        for r in mech_all: f.write(json.dumps(r, ensure_ascii=False) + '\n')
    with open(f'{AGG}/terms.tsv', 'w', encoding='utf-8') as f:
        for r in terms: f.write('\t'.join(x.replace('\t', ' ').replace('\n', ' ') for x in r) + '\n')
    # entity digests
    ents = json.load(open(f'{AGG}/entities_draft.json', encoding='utf-8')) if os.path.exists(f'{AGG}/entities_draft.json') else []
    name = {e['id']: e['name'] for e in ents}
    def nm(k):
        return f"{name.get(k, k)}〈{k}〉"
    sizes = {}
    allids = set(facts) | set(rels) | set(feats) | set(pots)
    for k in allids:
        lines = [f'# {nm(k)} 事實彙整', '', '欄位：[來源分塊] 事實｜出處｜原文引文｜可信度（explicit 省略）｜單元性質（main/character 省略）。分塊 c000–c040 主線、c041–c045 Scene0、c046–c089 角色劇情、c090–c095 服裝劇情、c096–c179 活動、c180–c181 鏡界、c182–c185 登入劇情', '']
        by_cat = collections.defaultdict(list)
        for o, cat, text, src, q, conf, cn in sorted(facts.get(k, [])):
            by_cat[cat or '其他'].append(f'- [c{o:03d}] {text}｜{src}' + (f'｜「{q}」' if q else '') + (f'｜{conf}' if conf and conf != 'explicit' else '') + (f'｜{cn}' if cn and cn not in ('main', 'character') else ''))
        for cat in sorted(by_cat, key=lambda c: -len(by_cat[c])):
            lines.append(f'## {cat}（{len(by_cat[cat])}）')
            lines.extend(by_cat[cat]); lines.append('')
        if rels.get(k):
            lines.append(f'## 關係（{len(rels[k])}）')
            for o, a, b, ty, text, src in sorted(rels[k]):
                other = b if a == k else a
                lines.append(f'- [c{o:03d}] 對象 {nm(other)}｜{ty}｜{text}｜{src}')
            lines.append('')
        if feats.get(k):
            lines.append(f'## 戰力表現（{len(feats[k])}）')
            lines.extend(f'- [c{o:03d}] {t}｜{s}' for o, t, s in sorted(feats[k])); lines.append('')
        if pots.get(k):
            lines.append(f'## 潛在可能（{len(pots[k])}）')
            lines.extend(f'- [c{o:03d}] {t}｜{s}' for o, t, s in sorted(pots[k])); lines.append('')
        if tls.get(k):
            lines.append(f'## 時間線事件（{len(tls[k])}）')
            lines.extend(f"- [c{r['o']:03d}] [{r['era']}] {r['when']}：{r['event']}｜{r['src']}" for r in sorted(tls[k], key=lambda r: r['o'])); lines.append('')
        lines.append('## 出現分塊：' + ' '.join(sorted(set(units_of.get(k, [])), key=lambda c: ORDER[c])))
        txt = '\n'.join(lines)
        safe = re.sub(r'[^0-9A-Za-z_\-]', '_', k) if not re.fullmatch(r'[0-9A-Za-z_\-]+', k) else k
        open(f'{FACTS}/{safe}.md', 'w', encoding='utf-8').write(txt)
        sizes[k] = len(txt)
    json.dump(sizes, open(f'{AGG}/digest_sizes.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    big = sorted(sizes.items(), key=lambda x: -x[1])[:30]
    print(len(sizes), 'digests; largest:', big[:15])

if __name__ == '__main__':
    {'keys': keys_cmd, 'digest': digest_cmd}[sys.argv[1]]()
