"""Second look: Remark F' (4).  Eleven elements with ((3,2,2,2,2); 0), twelve with ((3,3,2,2,2); 0) at a level of 5; the event
L_(5,i) from the definition (all signings, the divisors 5^i * 3^j), hill climbing on its size over the residues modulo 3^a.
usage: rsmall.py M SEED SECONDS"""
import sys, time, random
import numpy as np
from rlib import *
from rtest import rand_tree, build

m = int(sys.argv[1]); rng = random.Random(int(sys.argv[2])); T_END = time.time() + float(sys.argv[3])
sizes = (3, 2, 2, 2, 2) if m == 11 else (3, 3, 2, 2, 2); allowed = 38 if m == 11 else 50
E = signs(m); H = len(E); mods = {}
st = {'multisets': 0, 'nonempty': 0, 'largest': 0, 'failures': 0, 'hist': {}, 'triples': 0, 'diff5': 0, 'arg': None, 'by_modulus': {}}
def ev(c3, c5, a3, a5, lev):
    n = 3 ** a3 * 5 ** a5
    if n not in mods: mods[n] = Mod(n)
    M = mods[n]; B = build([c3, c5], [3 ** a3, 5 ** a5])
    divs = [d for d in M.divs if vp(d, 5) == lev]
    bad = M.bad(B, divs); S = np.zeros(H, bool)
    for d in divs: S |= bad[d]
    cnt = 2 * int(S.sum()); st['multisets'] += 1; st['by_modulus'][n] = st['by_modulus'].get(n, 0) + 1
    fg = fullgroups(B, n, 5)
    assert lev in fg and fg[lev][0][0] == sizes and fg[lev][0][1] == 0 and min(fg) == lev, (B, n, fg)
    if cnt:
        st['nonempty'] += 1; st['hist'][cnt] = st['hist'].get(cnt, 0) + 1
        if cnt > st['largest']: st['largest'] = cnt; st['arg'] = (B, n)
        if cnt > allowed: st['failures'] += 1; print('FAILURE', B, n, cnt, flush=True)
        rows = E[np.nonzero(S)[0]]; cls = fg[lev][0][2]; sg = [rows[:, T].sum(1) for T in cls]
        for a in range(5):
            for b in range(5):
                if sizes[a] == 2 and sizes[b] == 2 and np.any(sg[a] != sg[b]): st['failures'] += 1; print('FAILURE (f1)', B, n)
                if sizes[a] == 3 and sizes[b] == 2:
                    df = np.abs(sg[a] - sg[b]); st['triples'] += len(df); st['diff5'] += int((df == 5).sum())
                    if np.any(df != 3): st['failures'] += 1; print('FAILURE: sigma(T) - sigma(P) not +-3', B, n, flush=True)
    return cnt
while time.time() < T_END:
    a3 = rng.choice([1, 2, 2, 3, 4]); a5 = rng.choice([1, 1, 2]); lev = rng.randint(1, a5)
    idx = rng.sample(range(m), m); c5 = {}; pos = 0; digs = rng.sample(range(5), 5)
    for s, dg in zip(sizes, digs):
        for i in idx[pos:pos + s]: c5[i] = dg * 5 ** (lev - 1) + (rng.randrange(5) * 5 ** lev if a5 > lev and rng.random() < 0.3 else 0)
        pos += s
    u = rng.random()
    if u < 0.4: c3 = rand_tree(rng, range(m), 3, a3, 0.3)
    elif u < 0.7: pool = [rng.randrange(3 ** a3) for _ in range(rng.randint(2, 4))]; c3 = {i: rng.choice(pool) for i in range(m)}
    else: c3 = {i: rng.randrange(3 ** a3) for i in range(m)}
    cur = ev(c3, c5, a3, a5, lev)
    for _ in range(150):
        if time.time() > T_END: break
        i = rng.randrange(m); old = c3[i]; w = rng.random()
        if w < 0.45: c3[i] = c3[rng.randrange(m)]
        elif w < 0.85: c3[i] = (c3[i] + rng.randrange(1, 3) * 3 ** rng.randrange(a3)) % 3 ** a3
        else: c3[i] = rng.randrange(3 ** a3)
        if c3[i] == old: continue
        val = ev(c3, c5, a3, a5, lev)
        if val < cur: c3[i] = old
        else: cur = val
print('elements', m, 'structure', sizes, '; allowed', allowed, 'of', 2 * H)
print({k: (dict(sorted(v.items())) if isinstance(v, dict) else v) for k, v in st.items()})
