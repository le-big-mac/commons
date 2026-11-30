# one-off edit of my own rc20.py: for a large divisor only the rows x^r that are needed are computed (no whole table),
# so that Z_19845 fits into the 2 GB; and of place5.py: record whether P and P' lie in one class modulo 7.
p = 'rc20.py'
s = open(p).read()
old = '''    if d == 1:
        M = np.ones((m, 1), dtype=np.int64)
    else:
        M = tab[[b % d for b in B]].astype(np.int64)
'''
new = '''    if d == 1:
        M = np.ones((m, 1), dtype=np.int64)
    else:
        M = tab[[b % d for b in B]].astype(np.int64) if tab is not None else powrows(d, [b % d for b in B])
'''
assert s.count(old) == 1; s = s.replace(old, new)
old = '''    h = m // 2
    tab = powtable(d) if d > 1 else None
'''
new = '''    h = m // 2
    tab = powtable(d) if (d > 1 and d * (len(cyclo(d)) - 1) <= 10 ** 8) else None
'''
assert s.count(old) == 1; s = s.replace(old, new)
old = '''_sg = {}
def signs(k):'''
new = '''def powrows(d, rs):
    """the rows x^r modulo Phi_d for the residues rs only (for large d: no table is kept)"""
    ph = cyclo(d)
    f = len(ph) - 1
    low = np.array(ph[:f], dtype=np.int64)
    need = {}
    for r in rs: need.setdefault(r, None)
    v = np.zeros(f, dtype=np.int64); v[0] = 1
    for r in range(max(rs) + 1):
        if r in need: need[r] = v.copy()
        top = v[f - 1]
        w = np.empty(f, dtype=np.int64); w[1:] = v[:-1]; w[0] = 0
        if top: w -= top * low
        v = w
    return np.array([need[r] for r in rs], dtype=np.int64)

_sg = {}
def signs(k):'''
assert s.count(old) == 1; s = s.replace(old, new)
open(p, 'w').write(s)
p = 'place5.py'
s = open(p).read()
old = "    in4 = (r7[8] < 3, r7[9] < 3)\n"
new = "    in4 = (r7[8] < 3, r7[9] < 3, 'P and P-prime in ONE class of 7' if r7[8] == r7[9] else 'in two classes of 7')\n"
assert s.count(old) == 1; s = s.replace(old, new)
open(p, 'w').write(s)
# self-check of powrows against the table on a small divisor
import importlib, rc20, numpy as np
importlib.reload(rc20)
t = rc20.powtable(315)
rs = [0, 5, 17, 314, 200, 5]
assert (rc20.powrows(315, rs) == t[rs]).all()
print("rc20.py: rows only for large divisors (checked against the table at 315); place5.py: one more key")
