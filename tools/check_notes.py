#!/usr/bin/env python3
"""Report reader-note status: missing/invalid chunks, and suspiciously thin notes.
Usage: python3 check_notes.py [--next N]   (--next prints the next N missing ids, space-separated)"""
import json, os, sys
ids = [c['id'] for c in json.load(open('/home/user/chunks/_index.json'))]
miss, thin = [], []
for i in ids:
    p = f'/home/user/notes/{i}.json'
    try:
        d = json.load(open(p))
    except Exception:
        miss.append(i); continue
    ents = d.get('entities', [])
    nf = sum(len(e.get('facts', [])) for e in ents) if isinstance(ents, list) else len(ents)
    kb = os.path.getsize(p) // 1000
    if nf < 100 or kb < 50 or not d.get('units'):
        thin.append((i, kb, nf))
if '--next' in sys.argv:
    n = int(sys.argv[sys.argv.index('--next') + 1])
    print(' '.join(miss[:n])); sys.exit()
print(f'done {len(ids)-len(miss)}/{len(ids)}; missing {len(miss)}:', ' '.join(miss))
print('thin notes (id, KB, facts):', thin)
