# Referee's tests of the text's statements on single decorations, by exact counts over all signings (core.py).
# Every check is written from the STATEMENTS of the text (Lemmas N, C, E-circle, E5, E9, P', par. 7b (ii), Lemma S,
# the criterion for silence, the cell count of (1c), the weights of the shapes), not from its programs.
from fractions import Fraction as Fr
from collections import defaultdict
from core import measure_full, structure, factor, divisors, vp, lemmaC_bound, shape_weight, Gof, cc

SHAPE_CONST = {'0': Fr(1014671, 10 ** 6), '1a': Fr(1223051, 10 ** 6), '1b': Fr(1267958, 10 ** 6), '1c': Fr(1248953, 10 ** 6)}


class Stats:
    def __init__(self):
        self.n = 0
        self.c = defaultdict(lambda: dict(cases=0, pos=0, eq=0, fail=0, maxratio=Fr(0), where=None))
        self.fails = []
        self.maxK = {}
        self.byshape = defaultdict(int)

    def test(self, name, value, bound, where):
        """value <= bound ?  value, bound Fractions"""
        s = self.c[name]
        s['cases'] += 1
        if value > 0:
            s['pos'] += 1
            if bound == 0:
                s['fail'] += 1
                self.fails.append((name, where, str(value), str(bound)))
                return
            q = value / bound
            if q > s['maxratio']:
                s['maxratio'] = q
                s['where'] = where
            if value == bound:
                s['eq'] += 1
            if value > bound:
                s['fail'] += 1
                self.fails.append((name, where, str(value), str(bound)))

    def claim(self, name, ok, where):
        s = self.c[name]
        s['cases'] += 1
        if not ok:
            s['fail'] += 1
            self.fails.append((name, where))

    def report(self, out):
        out.write("decorations: %d; by shape: %s\n" % (self.n, dict(self.byshape)))
        for name in sorted(self.c):
            s = self.c[name]
            out.write("  %-34s cases %8d  positive %7d  equal %6d  FAIL %d  largest value/bound %s%s\n" % (
                name, s['cases'], s['pos'], s['eq'], s['fail'],
                ("%s = %.4f" % (s['maxratio'], float(s['maxratio']))) if s['pos'] else "-",
                ("  at %s" % (s['where'],)) if s['where'] else ""))
        for sh, (k, w) in sorted(self.maxK.items()):
            out.write("  largest K_same in shape %s: %s = %.6f at %s (text's constant %.6f)\n" % (sh, k, float(k), w, float(SHAPE_CONST[sh])))
        out.write("  FAILURES: %d\n" % len(self.fails))
        for f in self.fails[:40]:
            out.write("    %s\n" % (f,))
        out.flush()


def check(L, D, st):
    D = [b % L for b in D]
    r, tot, out, ks, ko, x3 = measure_full(L, D)
    live, info = structure(L, D)
    st.n += 1
    three = (L % 3 == 0)
    n1 = sum(1 for b in D if b % 3 == 1) if three else None
    n2 = sum(1 for b in D if b % 3 == 2) if three else None
    where0 = (L, tuple(sorted(D)))
    P = lambda c: Fr(c, tot)

    # ---- shape
    shapes = []
    sub = (None, None)
    i1 = None
    if not three or not live[3]:
        shapes = ['0']
    else:
        i1 = live[3][0]
        t = 3 ** (i1 - 1)
        d1 = 3 ** i1
        k3 = info[d1]['k']
        silent = (out[d1]['ex_same'] == 0)
        # criterion for silence (par. 6b)
        zc = [b for b in D if b % t == 0]
        na = sum(1 for b in zc if (b // t) % 3 == 1)
        nb = sum(1 for b in zc if (b // t) % 3 == 2)
        oth = defaultdict(int)
        for b in D:
            if b % t:
                oth[b % t] += 1
        Fo = sum(1 for v in oth.values() if v % 2)
        crit = (na - nb) % 2 == 1 or (na - Fo) % 2 == 1
        if crit:
            st.claim("criterion for silence => silent", silent, where0)
        if silent:
            shapes.append('1a')
        if k3 >= 2:
            shapes.append('1c')
        if k3 == 1 and not silent:
            shapes.append('1b')
            st.claim("(1b): all of D = 0 mod 3^(i1-1)", all(b % t == 0 for b in D), where0)
            m1 = sum(1 for b in D if (b // t) % 3 == 1)
            m2 = sum(1 for b in D if (b // t) % 3 == 2)
            st.claim("(1b): n1, n2 even >= 2 after division", m1 >= 2 and m2 >= 2 and m1 % 2 == 0 and m2 % 2 == 0, where0)
            sub = (m1, m2)
        # converse stated in Theorem 2 (1a): both classes occupied and not both even => silent
        if n1 >= 1 and n2 >= 1 and (n1 % 2 or n2 % 2):
            st.claim("types OO, mixed (both occupied) => silent", silent and i1 == 1, where0)
    for sh in shapes:
        st.byshape[sh] += 1
        if sh not in st.maxK or ks > st.maxK[sh][0]:
            st.maxK[sh] = (ks, where0)
        st.claim("K_same < the text's constant of the shape", ks < SHAPE_CONST[sh], where0)
    if '1b' in shapes:
        if len(live[3]) == 1:
            st.claim("(1b) no second level: K_same < 1.233630", ks < Fr(1233630, 10 ** 6), where0)
        if sub[0] <= 4 and sub[1] <= 4:
            st.claim("(1b) n1,n2 <= 4: K_same < 1.252332", ks < Fr(1252332, 10 ** 6), where0)

    sum_new_same = Fr(0)
    sum_non3 = Fr(0)
    for d in divisors(L):
        if d == 1:
            continue
        o = out[d]
        k = info[d]['k']
        full = info[d]['full']
        pat = info[d]['pat']
        where = (L, tuple(sorted(D)), d)
        fd = factor(d)
        sum_new_same += P(o['new_same'])
        if not (len(fd) == 1 and 3 in fd):
            sum_non3 += P(o['new_same'])
        # Lemma N: a new value needs d fully live for B
        if o['new'] > 0:
            st.claim("Lemma N: new => fully live", full, where)
        # second text's Lemma 5 for B
        if full:
            st.claim("k(d) >= G(d*)", k >= Gof(pat), where)
        # Lemma C, in its stronger form
        if o['new'] > 0:
            nm = "Lemma C (composite d)" if len(fd) >= 2 else "Lemma C (prime power d)"
            st.test(nm, P(o['ex']), lemmaC_bound(d, k), where)
        else:
            st.c["Lemma C: no new value at d"]['cases'] += 1
        # Lemma E-circle
        if len(fd) == 1:
            (p,) = fd
            st.test("Lemma E-circle", P(o['new_same']), Fr(1, 2 ** (k - 1) * 4 ** (p - 2)), where)
            if p == 3 and k == 1:
                st.test("Lemma E-circle, p=3, k=1: 17/128", P(o['new_same']), Fr(17, 128), where)
        if pat == {5: 1}:
            st.test("Lemma E5", P(o['new_same']), Fr(257, 32768), where)
        if three and n1 >= 2 and n2 >= 2 and n1 % 2 == 0 and n2 % 2 == 0 and pat == {3: 2}:
            st.test("Lemma E9", P(o['new_same']), Fr(17, 512), where)
            if n1 >= 6 or n2 >= 6:
                st.test("Lemma E9 with n1 or n2 >= 6", P(o['new_same']), Fr(17, 512), where)
        # Lemma P'
        if three and n1 % 2 == 0 and n2 % 2 == 0 and len(fd) == 2 and fd.get(3) == 1:
            (p,) = [q for q in fd if q != 3]
            if p >= 5:
                bd = Fr(1, 2 ** (k - 1)) * max(Fr(5 + 4 * (k - 1), 4 ** (p - 1)), (Fr(1, 2 * 4 ** (p - 2)) if k >= 2 else Fr(0)))
                st.test("Lemma P' (k=%s)" % (k if k <= 3 else '4+'), P(o['new_same']), bd, where)
                if n1 == 2 and n2 == 2 and p == 5:
                    bd2 = Fr(65, 16384) if k == 1 else Fr(4 + 2 * (k - 1), 256 * 2 ** (k - 1))
                    st.test("par. 7b (ii) (k=%s)" % (k if k <= 3 else '4+'), P(o['new_same']), bd2, where)
        # Lemma S
        if three and n1 in (2, 4) and n2 in (2, 4) and len(fd) == 1 and 3 in fd and full and pat[3] >= 2:
            j = pat[3]
            wj = Fr(17, 512) if j == 2 else Fr(1, 4 * 2 ** (2 * j - 2))
            st.test("Lemma S (%d,%d) rank %s" % (n1, n2, j if j <= 3 else '4+'), P(o['new_same']), 4 * cc(n1) * cc(n2) * wj, where)
        if three and n1 == 2 and n2 == 2 and d == 3:
            st.test("par. 7b (i): d=3 at most 1/8", P(o['new_same']), Fr(1, 8), where)
        # (1c): the cell count
        if full and 3 in fd and i1 is not None:
            k3 = info[3 ** i1]['k']
            st.claim("(1c) count: k(d) >= k3 + 2(j3-1)", k >= k3 + 2 * (pat[3] - 1), where)
        # the weights of the shapes
        for sh in shapes:
            if full:
                w = shape_weight(pat, sh, sub[0], sub[1])
                kind = "pure power of 3" if (len(pat) == 1 and 3 in pat) else ("prime power" if len(pat) == 1 else "composite")
                st.test("weight in shape %s, %s" % (sh, kind), P(o['new_same']), w, where)
            else:
                st.claim("not fully live => no new value", o['new'] == 0, where)
    st.claim("K_same <= 1 + sum of P(new, same)", ks <= 1 + sum_new_same, where0)
    # part F(4): the accounting with statement (X), and (X) itself (not this text's; a look only)
    st.claim("F4: K_same <= 1 + X3 + sum over d not a power of 3 of P(new, same)", ks <= 1 + P(x3) + sum_non3, where0)
    st.test("F4: (X) itself: X3 against 1/6", P(x3), Fr(1, 6), where0)
    return ks, ko
