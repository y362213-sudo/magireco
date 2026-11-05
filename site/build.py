#!/usr/bin/env python3
"""Build the static site: content/*.json (Traditional Chinese, Markdown) -> dist/ (HTML-in-JSON shards, hant + hans)."""
import json, os, re, sys, shutil, html as H
from pathlib import Path
import markdown
import opencc

ROOT = Path(__file__).resolve().parent
CONTENT = Path(os.environ.get('MJK_CONTENT', ROOT / 'content'))
DIST = Path(os.environ.get('MJK_DIST', ROOT / 'dist'))
T2S = opencc.OpenCC('t2s')

MD = markdown.Markdown(extensions=['tables', 'sane_lists'])

def jload(p, default=None):
    p = Path(p)
    if not p.exists():
        return default
    return json.loads(p.read_text(encoding='utf-8'))

# ---------------- registry ----------------
REG = jload(CONTENT / 'entities.json', [])
ENT = {e['id']: e for e in REG}
ALIAS = {}  # any name/alias/jp -> id, used to resolve [[name]] links
for e in REG:
    for nm in [e['name'], e.get('jp', '')] + list(e.get('aliases', [])):
        nm = (nm or '').strip()
        if nm and nm not in ALIAS:
            ALIAS[nm] = e['id']
    for k in e.get('keys', []):
        ALIAS.setdefault(k, e['id'])
STORY_IDS = {}  # unit code prefix -> story id (filled from stories.json)
MISSING = {}
BACKLINKS = {}  # target id -> set(source ids)
CUR_SRC = [None]

def resolve(ref):
    ref = ref.strip()
    if ref in ENT:
        return ref
    if ref.startswith('x:') and ref in ALIAS:
        return ALIAS[ref]
    if ref in ALIAS:
        return ALIAS[ref]
    r2 = ref.replace(' ', '').replace('　', '')
    for k, v in ALIAS.items():
        if k.replace(' ', '').replace('　', '') == r2:
            return v
    return None

LINK_RE = re.compile(r'\[\[([^\]\|]+?)(?:\|([^\]]+?))?\]\]')
SRC_RE = re.compile(r'\{\{src:([^}]*?)\}\}')

SCENE2STORY = jload(CONTENT / 'scene2story.json', {})
def story_for(src):
    for sc in re.findall(r'(?<!\d)(\d{6})(?=[-_]\d|\b|$)', src or ''):
        if sc in SCENE2STORY:
            return SCENE2STORY[sc]
    m = re.match(r'\s*(\d{3,6}(?:-\d+)?)', src or '')
    if not m:
        return None
    code = m.group(1)
    return STORY_IDS.get(code) or STORY_IDS.get(code.split('-')[0])

def pre(md_text):
    """Turn wiki links and source markers into raw HTML placeholders before Markdown."""
    if not md_text:
        return ''
    out_tokens = []
    def link(m):
        ref, label = m.group(1), m.group(2)
        rid = resolve(ref)
        lab = label or (ENT[rid]['name'] if rid else ref.split(':', 1)[-1])
        if not rid:
            MISSING[ref] = MISSING.get(ref, 0) + 1
            tok = f'<span class="e missing">{H.escape(lab)}</span>'
        else:
            if CUR_SRC[0] and CUR_SRC[0] != rid:
                BACKLINKS.setdefault(rid, set()).add(CUR_SRC[0])
            tok = f'<a class="e" href="#{rid}" data-e="{rid}">{H.escape(lab)}</a>'
        out_tokens.append(tok)
        return f'\u0000{len(out_tokens)-1}\u0000'
    def src(m):
        body = m.group(1)
        parts = body.split('|', 1)
        where = parts[0].strip()
        quote = parts[1].strip() if len(parts) > 1 else ''
        sid = story_for(where)
        tok = f'<sup class="fn" role="button" tabindex="0" data-src="{H.escape(where, True)}"' + (f' data-q="{H.escape(quote, True)}"' if quote else '') + (f' data-s="{sid}"' if sid else '') + '>※</sup>'
        out_tokens.append(tok)
        return f'\u0000{len(out_tokens)-1}\u0000'
    t = LINK_RE.sub(link, md_text)
    t = SRC_RE.sub(src, t)
    return t, out_tokens

def md(md_text, inline=False):
    if not md_text:
        return ''
    t, toks = pre(md_text)
    MD.reset()
    out = MD.convert(t)
    out = re.sub(r'\u0000(\d+)\u0000', lambda m: toks[int(m.group(1))], out)
    out = out.replace('<table>', '<div class="tbl"><table>').replace('</table>', '</table></div>')
    out = re.sub(r'<blockquote>\s*<p>\s*(?=[぀-ヿ])', '<blockquote class="jp" lang="ja"><p>', out)
    if inline:
        out = re.sub(r'^<p>(.*)</p>$', r'\1', out.strip(), flags=re.S)
    return out

def slug_sec(title, i):
    return f's{i+1}'

# ---------------- Simplified conversion (never touch Japanese) ----------------
PROTECT = re.compile(r'(data-q="[^"]*"|<blockquote class="jp" lang="ja">.*?</blockquote>|<span lang="ja">.*?</span>)', re.S)
SKIP_KEYS = {'j', 'jp', 'c', 'id', 'f', 'e', 's_id', 'href', 'shard'}

def to_hans_str(s):
    if not s:
        return s
    keep = []
    def k(m):
        keep.append(m.group(0)); return f'\u0001{len(keep)-1}\u0001'
    t = PROTECT.sub(k, s)
    t = T2S.convert(t)
    return re.sub(r'\u0001(\d+)\u0001', lambda m: keep[int(m.group(1))], t)

def to_hans(obj, key=None):
    if isinstance(obj, str):
        return obj if key in SKIP_KEYS else to_hans_str(obj)
    if isinstance(obj, list):
        return [to_hans(x, key) for x in obj]
    if isinstance(obj, dict):
        return {kk: to_hans(v, kk) for kk, v in obj.items()}
    return obj

def ents_hans(rows):
    out = []
    for r in rows:
        r = list(r)
        for i in (1, 3, 6):  # name, aliases, short
            r[i] = to_hans_str(r[i])
        out.append(r)
    return out

def strip_tags(s):
    return re.sub(r'<[^>]+>', '', s or '')

# ---------------- build ----------------
def build():
    if DIST.exists():
        shutil.rmtree(DIST)
    (DIST / 'data' / 'hant').mkdir(parents=True)
    (DIST / 'data' / 'hans').mkdir(parents=True)

    site = jload(CONTENT / 'site.json', {})
    groups = site.get('groups', [])
    group_name = {g['id']: g['t'] for g in groups}
    kind_name = site.get('kindName', {})

    # stories first (so src markers can link to them)
    stories = jload(CONTENT / 'stories.json', {'groups': []})
    for g in stories['groups']:
        for it in g['items']:
            for code in it.get('codes', []):
                STORY_IDS.setdefault(code, it['id'])

    # pages
    pages = {}
    pdir = CONTENT / 'pages'
    for f in sorted(pdir.glob('*.json')) if pdir.exists() else []:
        p = jload(f)
        pid = p['id']
        if pid not in ENT:
            print('page without registry entry:', pid, file=sys.stderr); continue
        CUR_SRC[0] = pid
        secs = []
        for i, s in enumerate(p.get('secs', [])):
            secs.append({'id': s.get('id') or slug_sec(s['t'], i), 't': s['t'], 'lv': s.get('lv', 2), 'h': md(s.get('md', ''))})
        info = [[k, md(v, inline=True)] for k, v in p.get('info', [])]
        rel = []
        for r in p.get('rel', []):
            to = resolve(r['to']) or r['to']
            if to in ENT and to != pid:
                BACKLINKS.setdefault(to, set()).add(pid)
            rel.append({'to': to, 'n': (ENT[to]['name'] if to in ENT else r['to'].split(':', 1)[-1]), 'ty': r.get('ty', ''), 'h': md(r.get('md', ''), inline=True)})
        pages[pid] = {'tag': md(p.get('tag', ''), inline=True), 'alias': p.get('alias', ''), 'info': info, 'secs': secs, 'rel': rel, 'relAfter': p.get('relAfter'), 'apps': [a for a in p.get('apps', [])]}
        CUR_SRC[0] = None

    # articles
    arts_meta, art_shards = {}, {}
    adir = CONTENT / 'articles'
    for f in sorted(adir.glob('*.json')) if adir.exists() else []:
        a = jload(f)
        slug = a['slug']
        CUR_SRC[0] = None
        secs = [{'id': s.get('id') or slug_sec(s['t'], i), 't': s['t'], 'lv': s.get('lv', 2), 'h': md(s.get('md', ''))} for i, s in enumerate(a.get('secs', []))]
        tiers = None
        if a.get('tiers'):
            tiers = [{'l': tr['l'], 's': tr.get('s', ''), 'm': [{'id': resolve(m.get('id', '')) if m.get('id') else None, 'n': m.get('n', ''), 'h': md(m.get('md', ''), inline=True)} for m in tr['m']]} for tr in a['tiers']]
        shard = f"art-{a['cat']}"
        art_shards.setdefault(shard, {})[slug] = {'t': a['t'], 'lede': md(a.get('lede', ''), inline=True), 'intro': md(a.get('intro', '')), 'secs': secs, 'tiers': tiers, 'see': [resolve(x) for x in a.get('see', []) if resolve(x)]}
        arts_meta[slug] = {'t': a['t'], 's': a.get('s', ''), 'cat': a['cat'], 'o': a.get('o', 50), 'f': shard}

    # timeline
    tl = jload(CONTENT / 'timeline.json', {'eras': [], 'ev': []})
    canon_name = site.get('canonName', {})
    tl_out = {'intro': md(tl.get('intro', '')), 'canonName': canon_name, 'canons': [[k, v] for k, v in canon_name.items()], 'eras': [], 'ev': []}
    for era in tl['eras']:
        n = sum(1 for x in tl['ev'] if x['e'] == era['id'])
        tl_out['eras'].append({'id': era['id'], 't': era['t'], 'r': era.get('r', ''), 'h': md(era.get('md', '')), 'n': n})
    st_title = {it['id']: it['t'] for g in stories['groups'] for it in g['items']}
    for x in tl['ev']:
        hh = md(x['md'], inline=True)
        sid = x.get('s') or story_for(x.get('src', '') or '')
        tl_out['ev'].append({'e': x['e'], 'w': x.get('w', ''), 'h': hh, 'c': x.get('c', 'main'), 's': sid, 'st': st_title.get(sid, ''), 'q': (strip_tags(hh) + ' ' + x.get('w', '') + ' ' + ' '.join(ENT[w]['name'] for w in x.get('who', []) if w in ENT)).lower()})

    # stories out
    st_out = {'intro': md(stories.get('intro', '')), 'canonName': canon_name, 'groups': []}
    for g in stories['groups']:
        items = []
        for it in g['items']:
            CUR_SRC[0] = None
            hh = md(it.get('md', ''))
            who = [resolve(w) for w in it.get('who', []) if resolve(w)]
            items.append({'id': it['id'], 't': it['t'], 'w': it.get('w', ''), 'c': it.get('c', ''), 'h': hh, 'who': who, 'q': (it['t'] + ' ' + strip_tags(hh)).lower()})
        st_out['groups'].append({'id': g['id'], 't': g['t'], 'items': items})

    # glossary: all non-character entities with pages + extra terms
    gl = jload(CONTENT / 'glossary.json', {'items': []})
    gl_items = []
    for e in REG:
        if e['kind'] in ('character', 'npc'):
            continue
        gl_items.append({'t': e['name'], 'j': e.get('jp', ''), 'id': e['id'] if e['id'] in pages else None, 'k': e['kind'], 'h': H.escape(e.get('short', ''))})
    for x in gl.get('items', []):
        hh = md(x.get('md', ''), inline=True)
        gl_items.append({'t': x['t'], 'j': x.get('j', ''), 'id': resolve(x['id']) if x.get('id') else None, 'k': x.get('k', 'term'), 'h': hh})
    seen = set(); gl_dedup = []
    for x in sorted(gl_items, key=lambda x: (x['id'] is None, x['t'])):
        key = x['t']
        if key in seen: continue
        seen.add(key); x['q'] = (x['t'] + ' ' + x['j'] + ' ' + strip_tags(x['h'])).lower(); gl_dedup.append(x)
    gl_dedup.sort(key=lambda x: x['j'] or x['t'])
    kinds_present = []
    for k, v in kind_name.items():
        if k in ('character', 'npc'): continue
        if any(x['k'] == k for x in gl_dedup): kinds_present.append([k, v])
    gl_out = {'intro': md(gl.get('intro', '')), 'kinds': kinds_present, 'items': gl_dedup}

    # magic
    mg = jload(CONTENT / 'magic.json', {'cats': [], 'rows': []})
    mg_out = {'intro': md(mg.get('intro', '')), 'outro': md(mg.get('outro', '')), 'cats': mg.get('cats', []), 'rows': []}
    for r in mg['rows']:
        rid = resolve(r['id']) or r['id']
        w, m = md(r.get('w', ''), inline=True), md(r.get('m', ''), inline=True)
        mg_out['rows'].append({'id': rid, 'w': w, 'm': m, 'cat': r.get('cat', ''), 'q': ((ENT.get(rid, {}).get('name', '')) + ' ' + ENT.get(rid, {}).get('jp', '') + ' ' + strip_tags(w) + ' ' + strip_tags(m)).lower()})

    # graph from relations
    links = {}
    for pid, p in pages.items():
        if ENT[pid]['kind'] not in ('character', 'npc'): continue
        for r in p['rel']:
            if r['to'] in ENT and ENT[r['to']]['kind'] in ('character', 'npc'):
                key = tuple(sorted([pid, r['to']]))
                links[key] = links.get(key, 0) + 1
    gnodes = sorted({x for k in links for x in k})
    g_groups = [g for g in groups if any(ENT[n].get('group') == g['id'] for n in gnodes)]
    graph = {'intro': site.get('graphIntro', ''), 'hint': site.get('graphHint', ''), 'groups': [{'id': g['id'], 't': g['t'], 'c': g.get('c', '#888')} for g in g_groups],
             'nodes': [{'id': n, 'g': ENT[n].get('group', '')} for n in gnodes], 'links': [{'a': a, 'b': b, 'w': w} for (a, b), w in links.items()]}

    # backlinks into pages
    for pid, p in pages.items():
        b = sorted(x for x in BACKLINKS.get(pid, set()) if x in ENT and x != pid and not any(r['to'] == x for r in p['rel']))
        p['back'] = b[:80]

    # shards for pages: by group
    shard_of = {}
    page_shards = {}
    for pid, p in pages.items():
        e = ENT[pid]
        sh = 'p-' + (e.get('group') or e['kind'])
        shard_of[pid] = sh
        page_shards.setdefault(sh, {})[pid] = p
    # small shards merge
    ents_rows = []
    order = {g['id']: i for i, g in enumerate(groups)}
    for e in sorted(REG, key=lambda e: (order.get(e.get('group'), 999), e.get('order', 9999), e['id'])):
        if e['id'] not in pages:
            continue
        ents_rows.append([e['id'], e['name'], e.get('jp', ''), '|'.join(e.get('aliases', [])), e['kind'], e.get('group', ''), e.get('short', ''), e.get('color', ''), shard_of.get(e['id'], '')])

    home = jload(CONTENT / 'home.json', {})
    home_out = {k: v for k, v in home.items()}
    for k in ('lede', 'intro'):
        if k in home_out: home_out[k] = md(home_out[k], inline=(k == 'lede'))
    home_out['facts'] = [md(f) for f in home.get('facts', [])]
    nchar = sum(1 for e in REG if e['kind'] == 'character' and e['id'] in pages)
    home_out['stats'] = [[str(nchar), site.get('statLabels', {}).get('chars', '位角色')], [str(len(tl_out['ev'])), site.get('statLabels', {}).get('events', '條時間線事件')], [str(len(pages) - nchar), site.get('statLabels', {}).get('ents', '個設定條目')], [str(sum(len(g['items']) for g in st_out['groups'])), site.get('statLabels', {}).get('stories', '篇劇情摘要')]]

    st_meta = {it['id']: [it['t'], g['id']] for g in st_out['groups'] for it in g['items']}
    st_order = {k: i for i, k in enumerate(st_meta)}
    for p in pages.values():
        p['apps'] = sorted({a for a in p.get('apps', []) if a in st_meta}, key=lambda a: st_order[a])
    meta = {'st': st_meta, 'stg': [[g['id'], g['t']] for g in st_out['groups']], 'ents': ents_rows, 'shard': shard_of, 'arts': arts_meta, 'groups': [{'id': g['id'], 't': g['t']} for g in groups], 'groupName': group_name, 'kindName': kind_name, 'blurb': site.get('blurb', {}), 'foot': md(site.get('foot', ''))}

    outputs = {'meta': meta, 'timeline': tl_out, 'stories': st_out, 'glossary': gl_out, 'magic': mg_out, 'graph': graph, 'home': home_out}
    outputs.update(page_shards)
    outputs.update(art_shards)
    for name, obj in outputs.items():
        (DIST / 'data' / 'hant' / f'{name}.json').write_text(json.dumps(obj, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
        if name == 'meta':
            o2 = to_hans({k: v for k, v in obj.items() if k != 'ents'}); o2['ents'] = ents_hans(obj['ents'])
        else:
            o2 = to_hans(obj)
        (DIST / 'data' / 'hans' / f'{name}.json').write_text(json.dumps(o2, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')

    # page
    tpl = (ROOT / 'src' / 'index.html').read_text(encoding='utf-8')
    css = (ROOT / 'src' / 'style.css').read_text(encoding='utf-8')
    js = (ROOT / 'src' / 'app.js').read_text(encoding='utf-8')
    page = tpl.replace('/*__CSS__*/', css).replace('/*__JS__*/', js)
    (DIST / 'index.html').write_text(page, encoding='utf-8')
    # standalone (for hosting outside the artifact viewer)
    std = '<!doctype html>\n<html lang="zh-Hant"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n' + page.replace('<noscript>', '</head><body><noscript>', 1) + '\n</body></html>\n'
    (DIST / 'standalone.html').write_text(std, encoding='utf-8')

    total = sum(f.stat().st_size for f in DIST.rglob('*') if f.is_file())
    print(f'pages={len(pages)} arts={len(arts_meta)} tl={len(tl_out["ev"])} stories={sum(len(g["items"]) for g in st_out["groups"])} files={sum(1 for _ in DIST.rglob("*.json"))} size={total/1e6:.1f}MB')
    if MISSING:
        top = sorted(MISSING.items(), key=lambda x: -x[1])[:60]
        print('unresolved links:', len(MISSING), top, file=sys.stderr)
        (DIST.parent / 'unresolved.json').write_text(json.dumps(MISSING, ensure_ascii=False, indent=1), encoding='utf-8')

if __name__ == '__main__':
    build()
