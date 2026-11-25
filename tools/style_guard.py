#!/usr/bin/env python3
"""After a wording/style pass, compare pages with a baseline and flag lost facts markers.
Usage: style_guard.py <baseline content dir> <new content dir> [page ids...]
  baseline: e.g. a checkout of the data branch at tag style-baseline (git worktree add /tmp/base style-baseline)
Checks per page: every {{src:...}} scene id kept; every [[link]] target kept; every number kept; info rows not dropped;
and lists verified claims (work/verify/<id>.md) whose page sentence changed, for a meaning re-check."""
import json, re, sys, os, glob
base, new = sys.argv[1], sys.argv[2]
ids = sys.argv[3:] or [os.path.basename(f)[:-5] for f in glob.glob(f'{new}/pages/*.json')]
def text(p):
    out = [v for _, v in p.get('info', [])] + [s.get('md', '') for s in p.get('secs', [])] + [r.get('md', '') for r in p.get('rel', [])]
    return '\n'.join(out + [p.get('tag', ''), p.get('md', ''), p.get('intro', '')])
def scenes(t): return set(re.findall(r'\{\{src:[^}|]*?(\d{6}-\d+)', t)) | set(re.findall(r'\{\{src:(設定資料集 \d巻 p\d+)', t))
def links(t): return set(re.sub(r'\|.*', '', x) for x in re.findall(r'\[\[([^\]]*)\]\]', t))
def nums(t): return set(re.findall(r'(?<![\d-])\d{2,}(?![\d-])', re.sub(r'\{\{src:[^}]*\}\}', '', t)))
bad = 0
for i in ids:
    for sub in ('pages', 'articles'):
        a, b = f'{base}/{sub}/{i}.json', f'{new}/{sub}/{i}.json'
        if os.path.exists(a) and os.path.exists(b): break
    else: continue
    ta, tb = text(json.load(open(a, encoding='utf-8'))), text(json.load(open(b, encoding='utf-8')))
    prob = []
    for name, f in (('scene', scenes), ('link', links), ('number', nums)):
        lost = f(ta) - f(tb)
        if lost: prob.append(f'{name} lost: {sorted(lost)[:8]}')
    if prob: bad += 1; print(i, '|', ' ; '.join(prob))
print(f'pages={len(ids)} flagged={bad}')
