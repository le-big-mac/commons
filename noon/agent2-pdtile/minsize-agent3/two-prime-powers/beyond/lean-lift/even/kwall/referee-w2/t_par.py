# Signing by signing (all signings, at most 14 elements): the paragraph "Cells" and "Parities" of W2's proof of
# Theorem 2, and the facts used in (C): on E the constants a_c, b_c exist with the parities read from D; v_d exists
# iff every cell has constants (for some v in the zero cell); on E some cell has s_1 not constant (Q_1(eta) != 0);
# on E_1 some cell with a_c != 0 lies in Cand when no cell is odd; E_0 inside the event of Proposition 1.
# usage: t_par.py SEED SECONDS
import sys, time
src = open(__file__.replace('t_par.py', 't_run.py')).read().split("plan = PLANS[mode]")[0]
argv = sys.argv
sys.argv = ['t_run.py', 'two', argv[1], argv[2]]
exec(src)
budget = float(argv[2])
stats = Counter()
bad = []
plans = [('cand + small', 75, 5, [('cand',), ('pairs', 'cand'), ('cand', 'pairs')], 14, 14),
         ('odd', 75, 5, [('oddW', 'oddW'), ('oddB', 'oddB'), ('oddW', 'oddW', 'pairs'), ('oddB', 'oddW', 'oddW')], 14, 14),
         ('e0', 75, 5, [('e0', 'e0'), ('e0', 'pairs'), ('e0',)], 14, 14),
         ('one', 15, 5, [('cand',), ('e0',), ('oddB',)], 14, 14),
         ('one21', 21, 7, [('cand',), ('e0',)], 14, 14),
         ('147', 147, 7, [('oddW', 'oddW'), ('cand',), ('e0', 'pairs')], 14, 14)]
seen = set()
while time.time() - t0 < budget:
    label, d, q, kts, mc, mt = rng.choice(plans)
    D = gen(d, q, rng.choice(kts), mc, mt)
    if D is None or (d, tuple(sorted(D))) in seen:
        continue
    seen.add((d, tuple(sorted(D))))
    r = len(D)
    m = d // 3
    m0 = m // q
    S = signs(r)
    ex, v = vals(S, D, d)
    new = ex.copy()
    exm, vm = vals(S, D, m)
    for p in (3, q):
        ex2, v2 = vals(S, D, d // p)
        new &= ~(ex2 & (v2 == v))
    E = new & (np.mod(v - r, 2) == 0)
    M = [np.zeros((r, m)) for _ in range(3)]
    for i, b in enumerate(D):
        M[b % 3][i, b % m] = 1
    s0, s1, s2 = S @ M[0], S @ M[1], S @ M[2]
    cells = sorted(set([0] + [b % m0 for b in D]))
    # existence through the cells
    allconst = np.ones(len(S), dtype=bool)
    acs, bcs, s1const = {}, {}, np.ones(len(S), dtype=bool)
    vcell = None
    for c in cells:
        ys = [(c + m0 * x) % m for x in range(q)]
        a = s1[:, ys] - s2[:, ys]
        b = s0[:, ys] - s1[:, ys]
        allconst &= np.all(a == a[:, :1], axis=1)
        if c == 0:
            # places x != 0 must agree; then v is fixed by the place 0: s0(0) + v - s1(0) = b
            allconst &= np.all(b[:, 1:] == b[:, 1:2], axis=1)
            vcell = b[:, 1] - b[:, 0]
            bcs[c] = b[:, 1]
        else:
            allconst &= np.all(b == b[:, :1], axis=1)
            bcs[c] = b[:, 0]
        acs[c] = a[:, 0]
        s1const &= np.all(s1[:, ys] == s1[:, ys][:, :1], axis=1)
    stats['decorations'] += 1
    stats[('decorations', d)] += 1
    if not np.array_equal(allconst, ex):
        bad.append(('cells iff', D, d))
    if np.any(ex & (vcell != v)):
        bad.append(('value from the zero cell', D, d))
    # v_m = v_d iff Q_1(eta) = 0 iff s_1 constant in every cell
    if np.any(ex & ((exm & (vm == v)) != s1const)):
        bad.append(('v_m = v_d iff s_1 constant in every cell', D, d))
    nE = int(E.sum())
    stats['E>0'] += nE > 0
    stats[('E>0', d)] += nE > 0
    if nE == 0:
        continue
    alpha = {c: sum(1 for b in D if b % 3 != 0 and b % m0 == c) % 2 for c in cells}
    beta = {c: sum(1 for b in D if b % 3 != 2 and b % m0 == c) % 2 for c in cells if c != 0}
    beta[0] = sum(beta.values()) % 2
    odd = [c for c in cells if alpha[c] or beta[c]]
    for c in cells:
        if np.any(np.mod(acs[c][E], 2) != alpha[c]) or np.any(np.mod(bcs[c][E], 2) != beta[c]):
            bad.append(('parity', c, D, d))
    if np.any(s1const[E]):
        bad.append(('s_1 constant in every cell on E', D, d))
    stats['with odd cells, E>0'] += bool(odd)
    anz = np.any(s1 != s2, axis=1)
    E1 = E & anz
    if E1.any():
        stats['E1>0'] += 1
        if not odd:
            cand = []
            for c in cells:
                cnt = [0] * q
                for b in D:
                    if b % 3 != 0 and b % m0 == c:
                        cnt[((b % m) - c) // m0] += 1
                if all(x >= 2 and x % 2 == 0 for x in cnt):
                    cand.append(c)
            hit = np.zeros(len(S), dtype=bool)
            for c in cand:
                hit |= (acs[c] != 0)
            if np.any(E1 & ~hit):
                bad.append(('E_1 without a cell of Cand with a_c != 0', D, d))
            stats['E1>0, no odd cell'] += 1
print('seed', argv[1], 'seconds', round(time.time() - t0))
print({str(k): v for k, v in sorted(stats.items(), key=str)})
print('FAILURES:', len(bad), bad[:10])
