#!/usr/bin/env python3
# Saves replies as they came, from my own session's record.   save.py IDS.tsv     IDS.tsv: name of the reply file (under ~/second/), task-id
# The reply is the text between <result> and </result> of the task notification that carries the task-id. Nothing is changed in it.
import json, os, sys, csv, hashlib
B = os.path.expanduser('~/second/'); S = os.path.expanduser('[the path of my session record]')
ids = [r for r in csv.reader(open(B + sys.argv[1]), delimiter='\t') if r and not r[0].startswith('#')]
want = {t: f for f, t in ids}; got = {}; dur = {}
with open(S, encoding='utf-8', errors='replace') as f:
    for line in f:
        if '"queue-operation"' not in line or '<result>' not in line: continue
        try: d = json.loads(line)
        except Exception: continue
        c = d.get('content')
        if not isinstance(c, str) or '<task-id>' not in c: continue
        tid = c.split('<task-id>')[1].split('</task-id>')[0]
        if tid in want and tid not in got and '<result>' in c: got[tid] = c[c.index('<result>') + 8:c.rindex('</result>')]
        if tid in want and tid not in dur and '<duration_ms>' in c: dur[tid] = int(c.split('<duration_ms>')[1].split('</duration_ms>')[0])
n = 0
for tid, fn in sorted(want.items(), key=lambda x: x[1]):
    if tid not in got: print(f'{fn}: no reply yet'); continue
    open(B + fn, 'w', encoding='utf-8').write(got[tid].strip() + '\n'); n += 1
print(f'{n} of {len(want)} replies saved')
if dur:
    import statistics
    m = sorted(d / 60000 for d in dur.values())
    with open(B + sys.argv[1].replace('.tsv', '') + '-minutes.tsv', 'w') as g:
        for tid, d in dur.items(): g.write(f'{want[tid]}\t{d / 60000:.2f}\n')
    print(f'minutes each copy took, from its notification: middle {statistics.median(m):.1f}, least {m[0]:.1f}, most {m[-1]:.1f}, in all {sum(m):.0f} ({len(m)} copies)')
