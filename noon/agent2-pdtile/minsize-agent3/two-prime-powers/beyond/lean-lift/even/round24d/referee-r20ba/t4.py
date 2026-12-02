"""Statement 5 on ALL sub-multisets of twenty-two elements of given multisets B that are one full group (6,6,4,4,4)
at level 1 of 5 (all signings of each U, every divisor prime to 3).  usage: t4.py WHICH"""
import sys, time
import numpy as np
import refcount as rc, refframe as rf

t0 = time.time()
LIMIT = 420.0
skipped = 0
which = sys.argv[1]
SETS = {
    'record': (467775, 1, [45270, 45826, 45826, 117603, 117603, 123045, 144075, 159401, 159401, 167160, 176247, 185604, 185604, 210579, 210579, 237630, 254022, 260715, 261378, 261378, 284727, 303312, 378282, 396867]),
}
if which != 'record':
    # a line of an output of t3.py delta2 / t2.py: take B=[...] and n=
    import re, ast
    txt = open(which).read().splitlines()[int(sys.argv[2])]
    n = int(re.search(r'n=(\d+)', txt).group(1))
    B = ast.literal_eval(txt[txt.index('B=') + 2:])
    lev = int(sys.argv[3]) if len(sys.argv) > 3 else 1
    SETS = {which + ':' + sys.argv[2]: (n, lev, B)}
for name, (n, i, B) in SETS.items():
    q = 5 ** i
    assert sorted((len(v) for v in rf.classes5(B, q).values()), reverse=True) == [6, 6, 4, 4, 4]
    seen = set(); done = []
    stats = {}
    for a in range(24):
        for b in range(a + 1, 24):
            U = [B[k] for k in range(24) if k not in (a, b)]
            key = tuple(sorted(U))
            if key in seen or time.time() - t0 > LIMIT:
                continue
            seen.add(key); done.append(key)
            o = rf.check5(U, n, i)
            s = stats.setdefault(o['u'], dict(n=0, Np=0, A=0, NmA=0))
            s['n'] += 1; s['Np'] = max(s['Np'], o['Np']); s['A'] = max(s['A'], o['A']); s['NmA'] = max(s['NmA'], o.get('NminusA', 0))
    for u, s in sorted(stats.items()):
        print('%s on Z_%d, sub-multisets with sizes %s: %d different; largest |N\'(U)| %d, largest |A(U)| %d, largest |N\'(U) minus A(U)| %d (Li + Lh = %s)' % (
            name, n, u, s['n'], s['Np'], s['A'], s['NmA'], sum(rf.Li_Lh(u)) if any(x % 2 for x in u) else '-'), flush=True)
print('ALL ASSERTIONS HELD (Statement 5 (a), (b), (c)) on %d different sub-multisets of twenty-two elements%s; %.0f s' % (len(done), '' if time.time() - t0 <= LIMIT else ' (STOPPED by the time limit: not all were counted)', time.time() - t0))
