# Referee's checks of W2's statements for one decoration D (residues modulo d, d = 3 q^j, q >= 5) at the divisor d.
from fractions import Fraction as Fr
from ev import *


def split_d(d):
    m = d // 3
    ps = primes_of(m)
    assert d % 3 == 0 and m % 3 != 0
    return m, ps


def check(D, d, fails, stats, kind, use_cells=True, do_i=True):
    """D: list of residues modulo d.  Appends to fails; updates stats."""
    m, ps = split_d(d)
    r = len(D)
    n = [sum(1 for b in D if b % 3 == t) for t in range(3)]
    assert n[1] % 2 == 0 and n[2] % 2 == 0
    m0 = m // rad(m)
    cells = sorted(set([0] + [b % m0 for b in D]))
    k = len(cells)
    if use_cells:
        e0, e1 = by_cells(D, d)
    else:
        _, e0, e1 = direct(D, d)
    den = 2 ** r
    pE0, pE1 = Fr(e0, den), Fr(e1, den)
    pE = pE0 + pE1
    rec = dict(D=sorted(D), d=d, k=k, n=n, pE0=pE0, pE1=pE1)

    def fail(what):
        fails.append((what, kind, dict(rec)))

    key = (kind, d)
    st = stats.setdefault(key, Counter())
    st['pairs'] += 1
    st['E>0'] += pE > 0
    st['E0>0'] += pE0 > 0
    st['E1>0'] += pE1 > 0
    st['both>0'] += (pE0 > 0 and pE1 > 0)
    st['r>16'] += r > 16
    # Proposition 1
    F = [b for b in D if b % 3 != 2]
    Fcells = set([0] + [b % m0 for b in F])
    e = k - len(Fcells)
    if do_i:
        if len(F) <= 18:
            pF = Fr(by_cells([b % m for b in F], m, layer=False)[0], 2 ** len(F))
            rhs = Fr(1, 4) * Fr(1, 2 ** e) * pF
            if pE0 > rhs:
                fail('P1(i)')
            st['P1(i) equal, positive'] += (pE0 == rhs and pE0 > 0)
            st['e>=1, rhs>0'] += (e >= 1 and rhs > 0)
            rec['rhs_i'] = rhs
    if len(ps) == 1:
        q = ps[0]
        lam = Fr(1, 2 ** (k - 1)) * Fr(1, 4 ** (q - 1))
        b_ii = min(lam, Fr(257, 131072)) if q == 5 else lam
    else:
        b_ii = Fr(1, 2 ** (k - 1)) * Fr(1, 4)
        for p in ps:
            b_ii *= Fr(1, 2 ** (p - 2))
    if pE0 > b_ii:
        fail('P1(ii)')
    if pE0 == b_ii:
        st['P1(ii) equal'] += 1
    if n[1] + n[2] <= 8 and pE1 > 0:
        fail('P1(iii)')
    st['n1+n2<=8'] += (n[1] + n[2] <= 8)
    st['layer>=6 somewhere'] += (max(n[1], n[2]) >= 6)
    if len(ps) != 1:
        st['E1>0, composite m'] += pE1 > 0
        base = b_ii * 2          # Lemma C: 2^-(k-1) prod_(p | d) 2^-(p-2), the prime 3 included (first run had b_ii * 4 by a slip)
        if pE > base:
            fail('LemmaC base')
        rec['ratio_base'] = pE / base
        st['max ratio to base x1000'] = max(st['max ratio to base x1000'], int(1000 * pE / base))
        return rec
    # Theorem 2
    q = ps[0]
    H = Hhat(q)
    alpha = {c: sum(1 for b in D if b % 3 != 0 and b % m0 == c) % 2 for c in cells}
    beta = {c: sum(1 for b in D if b % 3 != 2 and b % m0 == c) % 2 for c in cells if c != 0}
    beta[0] = sum(beta.values()) % 2
    odd = [c for c in cells if alpha[c] or beta[c]]
    if len(odd) == 1:
        fail('one odd cell')
    cand = []
    for c in cells:
        cnt = [0] * q
        for b in D:
            if b % 3 != 0 and b % m0 == c:
                cnt[((b % m) - c) // m0] += 1
        if all(x >= 2 and x % 2 == 0 for x in cnt):
            cand.append(c)
    rec['odd'] = len(odd)
    rec['cand'] = len(cand)
    if odd:
        st['case N'] += 1
        st['case N, E>0'] += pE > 0
        bN = Fr(1, 2 ** (k - 1)) * Fr(1, 4 ** (q - 2)) / 2
        if k < 2 or pE > bN:
            fail('T2(N)')
        if pE > 0:
            st['N max ratio x1e6'] = max(st['N max ratio x1e6'], int(10 ** 6 * pE / bN))
            st['N cells with E>0: k=%d' % k] += 1
    else:
        st['case C'] += 1
        st['case C, E1>0'] += pE1 > 0
        st['case C, cand=%d' % len(cand)] += 1
        if pE1 > 0:
            st['case C, E1>0, cand=%d, k=%d' % (len(cand), k)] += 1
        bC = H * Fr(1, 2 ** (k - 1))
        if pE1 > bC:
            fail('T2(C) E1')
        if not cand and pE1 > 0:
            fail('T2(C) E1 without Cand')
        if pE > b_ii + bC:
            fail('T2(C) sum')
        st['C max ratio E1 x1e6'] = max(st['C max ratio E1 x1e6'], int(10 ** 6 * pE1 / bC))
        st['C max ratio E x1e6'] = max(st['C max ratio E x1e6'], int(10 ** 6 * pE / (b_ii + bC)))
        # the sharper form that the proof gives: F 2^-((q-3)(F-1))
        if cand:
            Fc = len(cand)
            if pE1 > bC * Fc * Fr(1, 2 ** ((q - 3) * (Fc - 1))):
                fail('T2(C) with gamma')
    # e1's weight (ii) for all of E (W2's guess, not a claim) : record only
    if pE > b_ii:
        st['E above e1 weight (guess fails)'] += 1
        rec['above_e1'] = True
    st['max E/e1-weight x1e6'] = max(st['max E/e1-weight x1e6'], int(10 ** 6 * pE / b_ii))
    # Proposition 4
    if q == 5 and k == 1:
        st['P4 pairs'] += 1
        if cand:
            st['P4 pairs, cand'] += 1
            if pE0 > Fr(1, 2048) or pE > Fr(1281, 524288):
                fail('P4 cand')
            st['P4 max E0 x 2^20'] = max(st['P4 max E0 x 2^20'], int(2 ** 20 * pE0))
            st['P4 max E x 2^20'] = max(st['P4 max E x 2^20'], int(2 ** 20 * pE))
        else:
            if pE1 > 0 or pE > Fr(257, 131072):
                fail('P4 no cand')
    return rec


def show(stats, fails):
    for key in sorted(stats, key=str):
        print(key, dict(sorted(stats[key].items())))
    print('FAILURES:', len(fails))
    for f in fails[:40]:
        print('  ', f)
