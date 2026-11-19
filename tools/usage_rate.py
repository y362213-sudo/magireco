#!/usr/bin/env python3
"""Measure workflow-agent token use (excluding cache reads) in a time window, to compare with the user's usage screenshots.
Usage: usage_rate.py <from UTC ISO> <to UTC ISO> [project dir]
e.g. usage_rate.py 2026-11-19T04:29 2026-11-19T04:59"""
import json, glob, sys
lo, hi = sys.argv[1], sys.argv[2]
base = sys.argv[3] if len(sys.argv) > 3 else '/root/.claude/projects/-home-user-magireco'
t = c = 0
for f in glob.glob(f'{base}/**/agent-*.jsonl', recursive=True):
    for l in open(f):
        try: m = json.loads(l)
        except Exception: continue
        msg = m.get('message'); ts = m.get('timestamp', '')
        if isinstance(msg, dict) and msg.get('usage') and lo <= ts <= hi:
            u = msg['usage']; t += u.get('output_tokens', 0) + u.get('input_tokens', 0) + u.get('cache_creation_input_tokens', 0); c += u.get('cache_read_input_tokens', 0)
print(f'non-cache {t/1e6:.2f}M  cache-read {c/1e6:.1f}M  ≈ {t/156000:.0f}% of a 5h window (1% ≈ 15.6萬, 11/19 calibration)')
