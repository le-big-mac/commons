# Referee: Lemma H by itself, as stated ("any number of elements", any set Pi, q outside Pi, sub-multisets A):
# B with m elements (8..18) and the single structure at each prime of Pi (a subset of {3, 5, 7}, also EMPTY or one prime),
# q a prime outside Pi (5, 7, 11 or 13), a = 1 or 2, A a sub-multiset, every P inside Pi:
# the exact set of the signings of A bad at q^a D(P) (rk_lib, from the definition) against (H0) to (H3).
import sys, random, time
import numpy as np
sys.path.insert(0, '.')
import rk_lib as L

def single_digits(rnd, p, e, S, m):
    lvl = rnd.randint(1, e); r = [0] * m
    low = rnd.randrange(p) if lvl == 2 else 0
    dg = list(range(p)); rnd.shuffle(dg)
    for i in range(m):
        d = dg[1 + S.index(i)] if i in S else dg[0]
        r[i] = (d + (p * rnd.randrange(p) if e == 2 else 0)) if lvl == 1 else (low + p * d)
    return r, lvl

def q_digits(rnd, q, e, m, order):
    """random classes of q, with full groups likely: one or two groups at level e (or level 1)"""
    r = [0] * m
    style = rnd.random()
    if e == 1 or style < 0.4:
        # level 1: one group
        k = 0
        dg = list(range(q)); rnd.shuffle(dg)
        for t, i in enumerate(order):
            d = dg[t] if (t < q and rnd.random() < 0.9) else dg[rnd.randrange(min(q, max(2, rnd.randint(2, q))))]
            r[i] = d + (q * rnd.randrange(q) if e == 2 and rnd.random() < 0.5 else 0)
    else:
        # level 2: two or three groups (classes modulo q), each with its own digits
        ng = rnd.choice([1, 2, 2, 3]); cut = sorted(rnd.sample(range(1, m), ng - 1)) if ng > 1 else []
        bounds = [0] + cut + [m]; g1 = rnd.sample(range(q), ng)
        for g in range(ng):
            mem = order[bounds[g]:bounds[g + 1]]
            dg = list(range(q)); rnd.shuffle(dg)
            for t, i in enumerate(mem):
                d = dg[t] if (t < q and rnd.random() < 0.92) else dg[rnd.randrange(q)]
                if rnd.random() < 0.5 and t >= q: d = dg[(t - q) % q]     # doubles: classes of two
                r[i] = g1[g] + q * d
    return r

def H_set(B, A, q, a, P, Sp):
    """(H0) to (H3) for the sub-multiset A (list of indices of B); returns the codes of the signings of A (first sign +)"""
    Aset = set(A)
    PA = []
    for p in P:
        S = set(Sp[p])
        if S <= Aset: PA.append(p)
        elif S & Aset: return L.EMPTY                       # (H0) fails
    pos = {i: t for t, i in enumerate(A)}
    cls = {}
    for i in A: cls.setdefault(B[i] % q ** a, []).append(i)
    where = {}; used = set()
    for p in PA:                                              # (H1), the part on the multiset
        S = set(Sp[p])
        if used & S: return L.EMPTY
        used |= S
        c = {B[u] % q ** a for u in S}
        if len(c) != 1: return L.EMPTY
        where[p] = c.pop()
    rows = []
    for p in PA:
        for u in Sp[p][1:]: rows.append({pos[u]: 1, pos[Sp[p][0]]: -1})
    def form(key, members):
        r = {pos[i]: 1 for i in members}
        for p in PA:
            if where[p] == key:
                u = pos[Sp[p][0]]; r[u] = r.get(u, 0) - p
        return r
    kinds = set()
    for g in L.level_groups(B, A, q, a):
        forms = [form(B[c[0]] % q ** a, c) for c in g]
        if len(g) == q:
            kinds.add('full');
            if not any(len(c) == 1 for c in g): kinds.add('nosingle')
            f0 = forms[0]
            for f1 in forms[1:]:
                r = dict(f1)
                for i, c in f0.items(): r[i] = r.get(i, 0) - c
                rows.append(r)
        else: rows.extend(forms)
    nfull = sum(1 for g in L.level_groups(B, A, q, a) if len(g) == q)
    H_set.last = (nfull, 'nosingle' in kinds, len(PA), len(P))
    return L.solve(rows, len(A))

def main(seed, secs):
    rnd = random.Random(seed); t0 = time.time()
    st = {}
    def inc(k, v=1): st[k] = st.get(k, 0) + v
    while time.time() - t0 < secs:
        m = rnd.randint(8, 18)
        Pi = rnd.choice([(), (3,), (5,), (7,), (3, 5), (3, 7), (5, 7), (3, 5, 7), (3, 5, 7), (3, 5)])
        if any(m - (p - 1) < 2 for p in Pi): continue
        q = rnd.choice([x for x in (5, 5, 7, 7, 11, 13) if x not in Pi])
        exps = {p: rnd.choice([1, 1, 2]) for p in Pi}; exps[q] = rnd.choice([1, 2, 2])
        Sp = {}; digs = {}; lv = {}
        dis = rnd.random() < 0.7
        idx = list(range(m)); rnd.shuffle(idx); k = 0
        for p in Pi:
            if dis and k + p - 1 <= m: Sp[p] = sorted(idx[k:k + p - 1]); k += p - 1
            else: Sp[p] = sorted(rnd.sample(range(m), p - 1))
            digs[p], lv[p] = single_digits(rnd, p, exps[p], Sp[p], m)
        # order for q: keep the S_p together with some probability, so that they lie inside classes
        if rnd.random() < 0.6:
            rest = [i for i in range(m) if not any(i in Sp[p] for p in Pi)]; rnd.shuffle(rest)
            order = rest[:]
            blocks = [Sp[p] for p in Pi]
            order = rest + [i for b in blocks for i in b if True]
            seen = []
            for i in order:
                if i not in seen: seen.append(i)
            order = seen
            if rnd.random() < 0.5: order.reverse()
        else:
            order = list(range(m)); rnd.shuffle(order)
        digs[q] = q_digits(rnd, q, exps[q], m, order)
        n, B = L.crt_build(digs, exps)
        ok = True
        for p in Pi:
            s = L.single_structure(B, p, exps[p])
            if s is None or s[1] != Sp[p] or s[0] != lv[p]: ok = False
        if not ok: inc('plans dropped (not the single structure)'); continue
        inc('multisets B')
        for _ in range(6):
            u = rnd.random()
            if u < 0.25: A = list(range(m))
            else:
                size = rnd.randint(max(3, m - 6), m - 1) if u < 0.7 else rnd.randint(2, m - 1)
                A = sorted(rnd.sample(range(m), size))
                if rnd.random() < 0.5:   # put whole S_p in or out
                    As = set(A)
                    for p in Pi:
                        if rnd.random() < 0.6: As |= set(Sp[p])
                        elif rnd.random() < 0.5: As -= set(Sp[p])
                    A = sorted(As)
                    if not A: continue
            for a in range(1, exps[q] + 1):
                for P in L.subsets(list(Pi)):
                    d = [(q, a)] + [(p, lv[p]) for p in P]
                    exact = set(L.bad_at(B, d, A).tolist())
                    pred = set(H_set(B, A, q, a, P, Sp).tolist())
                    assert exact == pred, ('LEMMA H FAILS', n, B, A, q, a, P, Sp, len(exact), len(pred))
                    inc('cases (A, q, a, P)')
                    if exact:
                        inc('cases with a bad signing'); inc('bad signings (first sign +)', len(exact))
                        nfull, nos, npa, np_ = H_set.last
                        inc('  with a bad signing: %d full group(s)%s' % (nfull, ', one without a single element' if nos else ''))
                        inc('  with a bad signing: |P_A| = %d of |P| = %d' % (npa, np_))
                        inc('  with a bad signing: q = %d, Pi = %s, |A| %s m' % (q, Pi, '=' if len(A) == m else '<'))
    print('seed %d, %d s; Lemma H: exact set = the set with (H0) to (H3), ASSERTED in every case' % (seed, secs))
    for k in sorted(st): print('  %s: %d' % (k, st[k]))

main(int(sys.argv[1]), float(sys.argv[2]))
