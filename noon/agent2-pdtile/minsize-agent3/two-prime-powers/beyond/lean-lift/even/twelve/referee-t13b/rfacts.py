"""Referee (part b): the two quoted facts behind (f1), (f2), from the definition, all signings, every divisor.
(f1) "Four elements": a bad signing of four elements on an odd modulus has sum 0.
(f2) fact (beta): a bad signing of five elements has sum +-3 or five equal signs; and the referee's sharper form:
     if it is bad at a power of 3, the sum is +-3 (Remark 3.2 of the third text); five equal signs occur only at divisors with 5.
usage: rfacts.py SECONDS"""
import sys, time, random, itertools
import numpy as np
from rlib import *
from rtest import rand_tree, build

rng = random.Random(7); T_END = time.time() + float(sys.argv[1])
mods = {}
res = {}
def one(m, n, B, key):
    if n not in mods: mods[n] = Mod(n)
    M = mods[n]; E = signs(m); bad = M.bad(B)
    st = res.setdefault(key, {'multisets': 0, 'with a bad signing': 0, 'bad signings (first sign +)': 0, 'failures': 0, 'sum3': 0, 'sum5': 0})
    st['multisets'] += 1
    tot = np.zeros(len(E), bool); p3 = np.zeros(len(E), bool); w5 = np.zeros(len(E), bool)
    for d, b in bad.items():
        tot |= b
        if d > 1 and d == 3 ** vp(d, 3): p3 |= b
        if d % 5 == 0: w5 |= b
    if not tot.any(): return
    st['with a bad signing'] += 1; st['bad signings (first sign +)'] += int(tot.sum())
    s = np.abs(E.sum(1))
    if m == 4:
        if np.any(s[tot] != 0): st['failures'] += 1; print('FAILURE four', B, n)
    else:
        if bad[1].any(): st['failures'] += 1; print('FAILURE five, sum 0', B, n)
        if np.any((s[tot] != 3) & (s[tot] != 5)): st['failures'] += 1; print('FAILURE (beta)', B, n)
        if np.any(s[p3] != 3): st['failures'] += 1; print('FAILURE: bad at a power of 3 with sum not +-3', B, n)
        if np.any(tot & (s == 5) & ~w5): st['failures'] += 1; print('FAILURE: five equal signs, bad at no divisor with 5', B, n)
        if np.any(tot & (s == 3) & ~p3 ): st['sum3_not_at_power_of_3'] = st.get('sum3_not_at_power_of_3', 0) + 1
        st['sum3'] += int((s[tot] == 3).sum()); st['sum5'] += int((s[tot] == 5).sum())

for n in (15, 45):
    for m in (4, 5):
        for rest in itertools.combinations_with_replacement(range(n), m - 1):
            one(m, n, [0] + list(rest), 'all multisets with 0 on Z_%d, %d elements' % (n, m))
print('exhaustive part done at', round(time.time() - (T_END - float(sys.argv[1])), 1), 's', flush=True)
big = [75, 105, 135, 225, 315, 525, 675, 1155, 1575]
while time.time() < T_END:
    n = rng.choice(big); m = rng.choice([4, 5, 5]); f = factor(n)
    if rng.random() < 0.6:
        ms = [p ** a for p, a in f.items()]; B = build([rand_tree(rng, range(m), p, a, 0.5) for p, a in f.items()], ms)
        key = 'random tree-shaped, %d elements, moduli %s' % (m, big)
    else:
        B = [rng.randrange(n) for _ in range(m)]; key = 'random residues, %d elements, moduli %s' % (m, big)
    one(m, n, B, key)
for k, v in res.items(): print(k, ':', v)
