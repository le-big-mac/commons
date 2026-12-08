#!/usr/bin/env python3
# Saves each rater's reply as it came, from my own session's record, to rate/<A|B>/reply-<N>.txt.
#   save_replies.py rate/ids.tsv        ids.tsv: rater, batch, task-id (one row per rater instance; written by me as the instances are started)
# The reply is the text between <result> and </result> of the task notification that carries the task-id. Nothing is changed in it.
import json, os, sys, csv, hashlib
B = os.path.expanduser('~/checks/'); S = os.path.expanduser('[the path of my session record]')
ids = [r for r in csv.reader(open(B + sys.argv[1]), delimiter='\t') if r and not r[0].startswith('#')]
want = {t: (a, b) for a, b, t in ids}; got = {}
with open(S, encoding='utf-8', errors='replace') as f:
    for line in f:
        if '"queue-operation"' not in line or '<result>' not in line: continue
        try: d = json.loads(line)
        except Exception: continue
        c = d.get('content')
        if not isinstance(c, str) or '<task-id>' not in c: continue
        tid = c.split('<task-id>')[1].split('</task-id>')[0]
        if tid in want and tid not in got and '<result>' in c: got[tid] = c[c.index('<result>') + 8:c.rindex('</result>')]
for tid, (a, b) in sorted(want.items(), key=lambda x: x[1]):
    if tid not in got: print(f'rater {a} batch {b}: no reply yet'); continue
    p = B + f'rate/{a}/reply-{b}.txt'; open(p, 'w', encoding='utf-8').write(got[tid].strip() + '\n')
    n = sum(1 for l in got[tid].split('\n') if l.strip().startswith('F'))
    print(f'rater {a} batch {b}: {n} lines beginning with F; sha256 {hashlib.sha256(open(p, "rb").read()).hexdigest()[:16]}')
