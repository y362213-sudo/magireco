#!/usr/bin/env python3
"""Check a timeline era file: python3 tl_check.py <era.json>. Validates fields, then lints all md via check_page.py --part."""
import json, sys, subprocess, tempfile
p = json.load(open(sys.argv[1], encoding='utf-8'))
err = []
for k in ('era', 't', 'r', 'md', 'ev'):
    if k not in p: err.append(f'missing {k}')
C = {'main', 'side', 'character', 'event', 'gag', 'if', 'crossover'}
for i, e in enumerate(p.get('ev', [])):
    for k in ('w', 'md', 'c', 'src', 'who', 'k'):
        if k not in e: err.append(f'ev[{i}] missing {k}')
    if e.get('c') not in C: err.append(f'ev[{i}] bad c={e.get("c")}')
    if not isinstance(e.get('k'), (int, float)): err.append(f'ev[{i}] k not number')
print(f"events={len(p.get('ev', []))}")
for x in err[:30]: print('FIELD', x)
pseudo = {'md': p.get('md', ''), 'secs': [{'id': f'ev{i}', 't': e.get('w', ''), 'md': e.get('md', '')} for i, e in enumerate(p.get('ev', []))]}
with tempfile.NamedTemporaryFile('w', suffix='.json', delete=False, encoding='utf-8') as f:
    json.dump(pseudo, f, ensure_ascii=False); tmp = f.name
r = subprocess.run(['python3', '/home/user/tools/check_page.py', tmp, '--part'], capture_output=True, text=True)
print(r.stdout.strip()); print(r.stderr.strip())
