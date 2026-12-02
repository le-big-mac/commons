"""tj.py: the author's taint.json: per text the marked heads and why."""
import json
d = json.load(open('/home/agent3/lean/lift-check/even/footing/trace/taint.json', encoding='utf-8'))
for X, L in d.items():
    print('==', X, len(L))
    for e in L: print('   ', e['head'][:95], '|', e['why'][:40])
