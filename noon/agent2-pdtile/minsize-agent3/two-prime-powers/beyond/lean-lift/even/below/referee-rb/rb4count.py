# Referee RB, second look, point 3 (a): Statement 4 (the Rules for an even number of elements) by exact counts.
# Every signing, every divisor; "bad at d" by rbcore.bad_at (my first look's routine: integer vectors modulo Phi_d).
# The rules are those of rb24.py (written from the words of Statement 4), with the numbers of T24's "Given";
# "own numbers": the multiset's own counts in the place of NP, NU, O, os.
import sys, time, json, random
from fractions import Fraction
from math import comb
import numpy as np
import rbcore as C
import rb24 as R
from rblib import Bv, NPv, NUo, OSv, Zf, M

T0 = time.time()
cnt = C.cnt


def f_own(T, o, T2, o2):
    return (2 * T * T2 - (T - o) * (T2 - o2)) // 2


def analyze4(n, B, st, tag=''):
    m = len(B)
    assert m % 2 == 0
    j0, cl = C.split(B, n)
    divs = C.divisors(n)
    groups = [list(range(m))] if j0 is None else sorted(cl.values(), key=len, reverse=True)
    B = [B[i] for g in groups for i in g]
    c = [len(g) for g in groups]
    sizes = tuple(c)
    info = (n, tuple(B), sizes, tag)
    bad = {d: C.bad_at(B, d) for d in divs}
    tot = C.all_sums([1] * m)
    F0 = bad[1]
    assert np.array_equal(F0, tot == 0)
    Nset = np.zeros(1 << m, dtype=bool)
    II = np.zeros(1 << m, dtype=bool)
    III = np.zeros(1 << m, dtype=bool)
    Bad = np.zeros(1 << m, dtype=bool)
    for d in divs:
        Bad |= bad[d]
        if d % 3:
            Nset |= bad[d]
        if j0 is not None:
            if C.v3(d) == j0:
                II |= bad[d]
            elif C.v3(d) > j0:
                III |= bad[d]
    N0 = Nset & ~F0
    II0 = II & ~F0
    III0 = III & ~F0
    Bad0 = Bad & ~F0
    st.eq("(R0) Bad \\ F_0 = N' u (II \\ F_0) u (III \\ F_0), as an equality of sets", np.array_equal(Bad0, N0 | II0 | III0), info)
    st.rec("(R0) N'(B) against NP(m) of the Given", cnt(N0), NPv[m], info)
    kinds = R.cover(sizes)
    assert len(kinds) == 1
    kind = kinds[0]
    nII = cnt(II)
    nIII0 = cnt(III0)
    nBad0 = cnt(Bad0)
    E_, II_, III_, NP_, rowG, _ = R.row(sizes, NPv[m])
    st.rec("(Rows) the whole row by (R0) to (R6) with (R4'): bad outside F_0, " + kind, nBad0, rowG, info)
    rowB = min(rowG, R.row(sizes, NPv[m], useD=True, use6pp=True)[4])
    st.rec("(Rows) the whole row with (R6'') and rule D beside", nBad0, rowB, info)
    if kind.startswith('(m)'):
        st.eq('(R1) (m) or (m-1,1): II = III = empty', nII == 0 and cnt(III) == 0, info)
        return
    k = len(c)
    off = [0]
    for x in c:
        off.append(off[-1] + x)
    parts = [B[off[t]:off[t + 1]] for t in range(k)]
    cs = [C.all_sums([1 if off[t] <= i < off[t + 1] else 0 for i in range(m)]) for t in range(k)]
    T = []
    o = []
    z = []
    for t in range(k):
        allb = np.zeros(1 << c[t], dtype=bool)
        for d in divs:
            allb |= C.bad_at(parts[t], d)
        s_ = C.all_sums([1] * c[t])
        T.append(cnt(allb))
        if c[t] % 2 == 0:
            zt = cnt(allb & (s_ == 0))
            assert zt == Zf(c[t])
            z.append(zt)
            o.append(T[t] - zt)
        else:
            z.append(0)
            o.append(cnt(allb & (s_ != 3) & (s_ != -3)))
            if c[t] >= 3:
                st.rec('an odd class: bad signings with a sum other than +-3 against os(r) of the Given', o[t], OSv[c[t]], info)
        st.rec('a class: bad signings outside F_0 against O(r) of the Given', T[t] - z[t], R.O(c[t]), info)

    def pairN(i, j):
        A = parts[i] + parts[j]
        Na = np.zeros(1 << len(A), dtype=bool)
        for d in divs:
            if d % 3:
                Na |= C.bad_at(A, d)
        f0 = C.all_sums([1] * len(A)) == 0
        return cnt(Na), cnt(Na & ~f0)

    if k == 2:
        st.eq('(R1) two classes: II in N(B)', not (II & ~Nset).any(), info)
        if kind.startswith('two even'):
            st.rec('(R2) two even classes, Given numbers', nIII0, R.R2(sizes), info)
            st.rec('(R2) two even classes, own numbers', nIII0, (z[0] + o[0]) * (z[1] + o[1]) - z[0] * z[1], info)
        else:
            b0 = T[0] - o[0]
            b1 = T[1] - o[1]
            st.rec('(R3) PP with the Given numbers', nIII0, R.PP(*sizes), info)
            st.rec('(R3) f with the classes own numbers', nIII0, f_own(T[0], o[0], T[1], o[1]), info)
            st.rec('(R3) with an odd product under the half (O = T + 1, os = o for both classes), the integer part of the whole',
                   nIII0, (2 * (T[0] + 1) * (T[1] + 1) - (b0 + 1) * (b1 + 1)) // 2, info)
            st.rec('(R3) cases: both classes have bad signings of sum +-3 (1 = yes)', 1 if b0 * b1 > 0 else 0, 1, info)
            st.rec('(R3) cases: both classes have bad signings with another sum (1 = yes)', 1 if (o[0] > 0 and o[1] > 0) else 0, 1, info)
            st.rec('(R3) cases: III has a signing of sum 0 (1 = yes)', 1 if cnt(III & F0) > 0 else 0, 1, info)
        return
    # three classes
    if kind.startswith('three even'):
        eqs = (cs[0] == cs[1]) & (cs[1] == cs[2])
        E = eqs & ~F0
        st.eq('(R4) E lies in II; |E| by the formula; bad at 3^(j0) iff equal sums', cnt(E) == R.Esum(*sizes) and not (E & ~II).any() and np.array_equal(bad[3 ** j0], eqs), info)
        Sp = II0 & ~eqs
        st.rec("(R4), (R4') S' against its bound, Given numbers", cnt(Sp), R.Sprime(*sizes), info)
        st.rec("(D3) S' with rule D beside, Given numbers", cnt(Sp), R.Sprime(*sizes, useD=True), info)
        st.rec('(R2) three even classes, Given numbers', nIII0, R.R2(sizes), info)
        p1 = p2 = 1
        for t in range(3):
            p1 *= z[t] + o[t]
            p2 *= z[t]
        st.rec('(R2) three even classes, own numbers', nIII0, p1 - p2, info)
        pp = {}
        for (i, j) in ((0, 1), (0, 2), (1, 2)):
            pp[(i, j)] = pairN(i, j)[1]
        Dm = II & (cs[0] != cs[1]) & (cs[0] != cs[2]) & (cs[1] != cs[2])
        st.rec('rule D, three even classes, delta with the Given numbers', cnt(Dm), min(NPv[c[0] + c[1]] * 2 ** c[2], NPv[c[0] + c[2]] * 2 ** c[1], NPv[c[1] + c[2]] * 2 ** c[0]), info)
        for t in range(3):
            o1, o2 = [q for q in range(3) if q != t]
            SD = (II & ~eqs & (cs[o1] == cs[o2])) | Dm
            pa = pp[tuple(sorted((t, o1)))]
            pb = pp[tuple(sorted((t, o2)))]
            st.rec("(R4) S_C u D against t_C, the integer part of p p'/2, own numbers", cnt(SD), (pa * pb) // 2, info)
            st.rec("(R4) S_C u D against the integer part of (p+1)(p'+1)/2 (own numbers raised by one: odd)", cnt(SD), ((pa + 1) * (pb + 1)) // 2, info)
        return
    if kind.startswith('three classes, one of one'):
        s1 = max(t for t in range(3) if c[t] == 1)
        oth = [t for t in range(3) if t != s1]
        nA = pairN(*sorted((oth[0], s1)))[0]
        nC = pairN(*sorted((oth[1], s1)))[0]
        st.rec('(R5) |II|, Given numbers', nII, R.R5(c[oth[0]], c[oth[1]]), info)
        st.rec('(R5) |II|, own numbers', nII, 2 * (nA // 2) * (nC // 2), info)
        st.rec('(R5) |II|, own numbers raised by one (odd), halves rounded down', nII, 2 * ((nA + 1) // 2) * ((nC + 1) // 2), info)
        st.eq('(R5) III = empty', cnt(III) == 0, info)
        return
    # (R6)
    ox = [t for t in range(3) if c[t] % 2 == 0][0]
    p, q = [t for t in range(3) if t != ox]
    x, y, zz = c[ox], c[p], c[q]
    nNxy = pairN(*sorted((ox, p)))[0]
    nNxz = pairN(*sorted((ox, q)))[0]
    nPyz = pairN(*sorted((p, q)))[1]
    st.eq("(R6'') (a) no signing of II is bad at 3^(j0)", not bad[3 ** j0].any(), info)
    IIeq = II & (cs[p] == cs[q])
    IIne = II & (cs[p] != cs[q])
    st.rec("(R6'') (b), Given numbers", cnt(IIeq), min(R.NU(x + y) * M(zz), R.NU(x + zz) * M(y)), info)
    st.rec("(R6'') (c), Given numbers", cnt(IIne), R.NP(y + zz) * 2 ** x, info)
    st.rec("(R6'') |II|, Given numbers", nII, R.R6pp(x, y, zz), info)
    st.rec('(R6) |II|, Given numbers', nII, R.R6(x, y, zz), info)

    def one(nA, nB, zs, add):
        return nA * min((nB + add) // 2, M(zs) + (nPyz + add) // 2, 2 ** zs)
    st.rec('(R6) |II|, own numbers', nII, min(one(nNxy, nNxz, zz, 0), one(nNxz, nNxy, y, 0)), info)
    st.rec('(R6) |II|, the halved own numbers raised by one (odd), halves rounded down', nII, min(one(nNxy, nNxz, zz, 1), one(nNxz, nNxy, y, 1)), info)
    st.rec('(R6) III \\ F_0, Given numbers', nIII0, Zf(x) * R.PP(y, zz) + R.O(x) * R.O(y) * R.O(zz), info)
    fo = f_own(T[p], o[p], T[q], o[q])
    st.rec('(R6) III \\ F_0, own numbers', nIII0, z[ox] * fo + o[ox] * T[p] * T[q], info)
    st.rec('(R6) III \\ F_0 with sum 0 on X against Z(x) f(own numbers of Y, Z)', cnt(III0 & (cs[ox] == 0)), z[ox] * fo, info)
    st.rec('(R6) III with a sum other than 0 on X against (own) O(x) O(y) O(z)', cnt(III & (cs[ox] != 0)), o[ox] * T[p] * T[q], info)
    st.rec('(R6) cases: III has a signing of sum 0 (1 = yes)', 1 if cnt(III & F0) > 0 else 0, 1, info)


EV = [(2, 0, 0), (2, 2, 0), (2, 2, 2), (4, 2, 2), (4, 0, 0), (4, 4, 2), (4, 2, 0), (6, 2, 2), (4, 4, 4), (2, 2, 4), (6, 0, 0), (6, 4, 2)]
OD = [(1, 0, 0), (1, 1, 1), (3, 1, 1), (3, 3, 1), (3, 3, 3), (5, 1, 1), (5, 3, 1), (3, 0, 0), (5, 3, 3), (1, 1, 3), (7, 1, 1), (5, 5, 1), (5, 0, 0), (3, 2, 0), (7, 3, 1)]


def gen_nine(rnd, mlo, mhi):
    n = rnd.choice([9, 27, 27, 45, 45, 63, 135])
    k = rnd.choice([2, 2, 3, 3, 3])
    pools = [rnd.choice(['e', 'o']) for _ in range(k)]
    if pools.count('o') not in (0, 2):
        return None
    B = []
    heavy = rnd.random() < 0.4
    for t in range(k):
        tri = list(rnd.choice(EV if pools[t] == 'e' else OD))
        rnd.shuffle(tri)
        for u, a in enumerate(tri):
            if a == 0:
                continue
            cd = [b for b in range(n) if b % 9 == (t + 3 * u) % 9]
            if heavy:
                B += [rnd.choice(cd)] * a
            else:
                B += [rnd.choice(cd) for _ in range(a)]
    if not (mlo <= len(B) <= mhi) or len(B) % 2:
        return None
    return n, B, 'nine n=%d' % n


KL = [(0, 1), (0, 2), (1, 0), (2, 0), (1, 1), (2, 2), (1, -1), (1, 2), (2, 1), (2, -2), (1, 3), (2, 4), (1, -2), (3, 1)]


def gen_planted(rnd, mlo, mhi):
    n = rnd.choice([15, 15, 15, 45, 45, 105, 105, 75, 135, 21, 63, 315])
    e = rnd.choice([p for p in (5, 7) if n % p == 0])
    lvl = rnd.randint(1, C.v3(n))
    wide = rnd.random() < 0.3
    cX = [rnd.choice([-2, -1, -1, 0, 0, 0, 1, 1, 2]) if wide else rnd.choice([-1, 0, 0, 0, 1]) for _ in range(e)]
    k, l = rnd.choice(KL)
    if rnd.random() < 0.5:
        k, l = -k, -l
    B = C.planted(rnd, n, e, lvl, cX, k, l, rnd.random() < 0.5, rnd.choice([0, 0, 0, 1, 1, 2]), rnd.choice([0, 0, 0, 0, 1, 2]))
    if not (mlo <= len(B) <= mhi) or len(B) % 2:
        return None
    return n, B, 'planted n=%d e=%d lvl=%d k=%d l=%d' % (n, e, lvl, k, l)


def gen_random(rnd, mlo, mhi):
    n = rnd.choice([9, 15, 27, 45, 75, 105, 135, 63, 81])
    res = [rnd.randrange(n) for _ in range(rnd.randint(3, 8))]
    mm = 2 * rnd.randint((mlo + 1) // 2, mhi // 2)
    return n, [rnd.choice(res) for _ in range(mm)], 'random'


def main():
    tag = sys.argv[1]
    seed = int(sys.argv[2])
    mlo, mhi = int(sys.argv[3]), int(sys.argv[4])
    quota = int(sys.argv[5])
    tlimit = float(sys.argv[6])
    rnd = random.Random(seed)
    st = C.Stats()
    done = 0
    bym = {}
    bykind = {}
    if tag.startswith('hand'):
        todo = [t for t in C.hand() + C.hand22() if len(t[1]) % 2 == 0 and mlo <= len(t[1]) <= mhi]
        for (n, B, name) in todo:
            analyze4(n, B, st, name)
            done += 1
            bym[len(B)] = bym.get(len(B), 0) + 1
    else:
        seen = {}
        tries = 0
        while time.time() - T0 < tlimit and tries < 300000:
            tries += 1
            u = rnd.random()
            if tag.startswith('nine'):
                g = gen_nine(rnd, mlo, mhi)
            elif u < 0.45:
                g = gen_nine(rnd, mlo, mhi)
            elif u < 0.9:
                g = gen_planted(rnd, mlo, mhi)
            else:
                g = gen_random(rnd, mlo, mhi)
            if g is None:
                continue
            n, B, name = g
            j0, cl = C.split(B, n)
            szs = (len(B),) if j0 is None else tuple(sorted((len(v) for v in cl.values()), reverse=True))
            kd = R.cover(szs)[0]
            key = (name.split(' ')[0], len(B), kd, n)
            if seen.get(key, 0) >= quota:
                continue
            seen[key] = seen.get(key, 0) + 1
            analyze4(n, B, st, name)
            done += 1
            bym[len(B)] = bym.get(len(B), 0) + 1
            bykind[kd] = bykind.get(kd, 0) + 1
            if done % 200 == 0:
                print('... %d multisets, elapsed %.0f s' % (done, time.time() - T0), flush=True)
    print('RUN %s seed %d sizes %d..%d: multisets analysed: %d ; by number of elements: %s ; by rule: %s ; elapsed %.0f s'
          % (tag, seed, mlo, mhi, done, sorted(bym.items()), sorted(bykind.items()), time.time() - T0))
    for key in sorted(st.d):
        e = st.d[key]
        best = '-' if e[2] is None else '%d / %s  (%.4f) split %s' % (e[2][0], e[2][1], e[2][0] / float(e[2][2]), e[2][3][2])
        print('%s | %d | %d | %s | viol=%d' % (key, e[0], e[1], best, e[3]))
    print('VIOLATIONS: %d' % len(st.viol))
    for v in st.viol[:40]:
        print('  VIOLATION', v)
    js = {key: [e[0], e[1], None if e[2] is None else [e[2][0], e[2][1], list(map(str, e[2][3]))], e[3]] for key, e in st.d.items()}
    json.dump({'tag': tag, 'done': done, 'bym': bym, 'stats': js, 'nviol': len(st.viol)}, open('rb4count-%s.json' % tag, 'w'))


if __name__ == '__main__':
    main()
