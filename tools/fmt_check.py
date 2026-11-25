#!/usr/bin/env python3
"""Check a format-unification output file: fmt_check.py work/fmt/out_NN.json  (maps row id -> new value; batch file is inferred)."""
import json, re, sys, subprocess, tempfile, glob
out = json.load(open(sys.argv[1], encoding='utf-8'))
orig = {}
for f in glob.glob('/home/user/work/fmt/batch_*.json'):
    for r in json.load(open(f, encoding='utf-8')): orig[r['id']] = r['value']
KANA = re.compile(r'[぀-ヿ]')
def links(t): return sorted(set(re.sub(r'\|.*', '', x) for x in re.findall(r'\[\[([^\]]*)\]\]', t)))
def srcs(t): return [re.sub(r'\|.*', '', x).strip() for x in re.findall(r'\{\{src:([^}]*)\}\}', t)]
def bare(t):
    t = re.sub(r'\{\{src:[^}]*\}\}', '', t); t = re.sub(r'\[\[[^\]]*\]\]', '', t)
    return re.sub(r'（[^（）]*）', '', t)
bad = 0
for k, v in out.items():
    if k not in orig: print('UNKNOWN id', k); bad += 1; continue
    o = orig[k]; prob = []
    if links(o) != links(v): prob.append(f'links changed {links(o)} -> {links(v)}')
    lost = [s for s in srcs(o) if s not in srcs(v)]
    if lost: prob.append(f'src removed {lost}')
    if KANA.search(bare(v)): prob.append('kana still in text: ' + bare(v)[:60])
    for x in re.findall(r'（([^（）]*)）', re.sub(r'\{\{src:[^}]*\}\}', '', v)):
        if len(re.findall(r'[぀-ゟ]', x)) >= 6: prob.append('Japanese sentence in parentheses: ' + x[:40])
    if '{{src' in v and not re.search(r'\{\{src:[^}|]+ \d{6}-\d+', v): prob.append('src without scene id?')
    if prob: bad += 1; print(k, '|', ' ; '.join(prob))
pseudo = {'secs': [{'id': f's{i}', 't': k, 'md': v} for i, (k, v) in enumerate(out.items())]}
with tempfile.NamedTemporaryFile('w', suffix='.json', delete=False, encoding='utf-8') as f: json.dump(pseudo, f, ensure_ascii=False); tmp = f.name
r = subprocess.run(['python3', '/home/user/tools/check_page.py', tmp, '--part'], capture_output=True, text=True)
print(r.stdout.strip().split('\n', 1)[-1])
print(f'rows={len(out)} problems={bad}')
