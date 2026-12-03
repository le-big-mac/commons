# core26.py : the recursion.  Sizes in rising order; every row of a size is formed by function A (rowsa26) and by
# function B (rowsb26) and the two numbers are asserted equal; a guard refuses any number b(r), os(r) with r >= m
# and any NP(r), NU(r) with r > m while the rows of size m are formed.
from math import comb, isqrt
import rowsa26 as A
import rowsb26 as B
import inputs26
import ucalc26


def Z(r):
    return comb(r, r // 2) if r % 2 == 0 else 0


def splits(m):
    out = [(m,)]
    out += [(a, m - a) for a in range(m - 1, 0, -1) if a >= m - a]
    for x in range(m - 2, 0, -1):
        for y in range(min(x, m - x - 1), 0, -1):
            z = m - x - y
            if 1 <= z <= y:
                out.append((x, y, z))
    return out


class Env:
    def __init__(self):
        self.bd, self.NPd, self.NUd, self.osd = {}, {}, {}, {}
        self.size = None          # the size whose rows are being formed
        self.log = set()

    def _take(self, kind, r):
        if self.size is not None:
            if kind in ('b', 'os'):
                assert r < self.size, ('a number of the size itself or of a larger size', kind, r, self.size)
            else:
                assert r <= self.size, ('a number of a larger size', kind, r, self.size)
        self.log.add((kind, r))

    def b(self, r):
        self._take('b', r)
        return self.bd[r]

    def NP(self, r):
        assert r % 2 == 0
        self._take('NP', r)
        return self.NPd[r]

    def NU(self, r):
        if r % 2:
            self._take('NU', r)
            return self.NUd[r]
        self._take('NP', r)
        return Z(r) + self.NPd[r]

    def os(self, r):
        assert r % 2 == 1
        self._take('os', r)
        return self.osd[r]

    def O(self, r):
        return self.b(r) - Z(r)


def limit(m):
    """the largest integer X with X^2 * m < 4^m"""
    L = isqrt((4 ** m - 1) // m)
    assert L * L * m < 4 ** m and (L + 1) * (L + 1) * m >= 4 ** m
    return L


def share5(X, m):
    """X * sqrt(m) / 2^m to five places, rounded up: the least k with (k/10^5)^2 >= X^2 m / 4^m"""
    N = X * X * m * 10 ** 10
    c = -(-N // 4 ** m)
    k = isqrt(c - 1) + 1 if c >= 1 else 0
    assert k * k * 4 ** m >= N and (k == 0 or (k - 1) * (k - 1) * 4 ** m < N)
    return k


def fmt5(k):
    return '%d.%05d' % (k // 10 ** 5, k % 10 ** 5)


def read_inputs():
    b, NP, NU, os_ = inputs26.t24_given()
    ru, rc = inputs26.r_u_list()
    jn = inputs26.j_np()
    jv = inputs26.joined_values()
    return dict(b=b, NP=NP, NU=NU, os=os_, U=ru, J=jn, b24=jv[24][0], joined=jv)


def build(inp, upto=38, opt=None, osvariant='smaller', np_over=None, b24=None, nu_over=None, keep_rows=True, check_exact=True, start=25):
    """the recursion up to the size `upto`.
    osvariant: 'smaller' = for each odd r <= 21 the smaller of T24's os(r) and the number of (O6) with Remark O7;
               'given'   = T24's os(r) for r <= 21.   From 23 on always the number of (O6) (with Remark O7 if opt.O7).
    np_over: other numbers NP(r) for r >= 26 (dict); b24: another b(24); nu_over: other NU(r) for odd r >= 25."""
    if opt is None:
        opt = A.Opt()
    env = Env()
    env.bd = dict(inp['b'])
    env.bd[24] = inp['b24'] if b24 is None else b24
    env.NPd = dict(inp['NP'])
    for m in range(26, upto + 1, 2):
        env.NPd[m] = inputs26.j_np_formula(m)
        if m in inp['J']:
            assert env.NPd[m] == inp['J'][m]            # the printed number of J and its formula agree
    if np_over:
        env.NPd.update(np_over)
    env.NUd = dict(inp['NU'])
    for m in range(25, upto + 1, 2):
        if m in inp['U']:
            env.NUd[m] = inp['U'][m]
        else:
            env.NUd[m] = ucalc26.U(m)[0]                # beyond R's printed list (41): my own evaluation of Statement 3
    if nu_over:
        env.NUd.update(nu_over)
    res = {}
    for m in range(3, upto + 1):
        if m % 2 == 0 and m < min(24, start):
            continue
        rows = []
        env.size = m
        for sp in splits(m):
            env.log = set()
            if m % 2:
                hits = A.odd_sentence(m, sp)
                assert len(hits) == 1, (m, sp, hits)
                na = A.odd_row(env, m, sp, opt)
                oa = A.odd_os_row(env, m, sp, opt)
                t = B.odd_terms(env, m, sp, opt)
                assert na == t['number'] and oa == t['os'], (m, sp, na, t, oa)
                assert oa <= na
                # the same row without Remark O7 (for the rule (O6) alone)
                t['os_noO7'] = A.odd_os_row(env, m, sp, A.Opt(D=opt.D, R4p=opt.R4p, R6pp=opt.R6pp, O7=False, D4=opt.D4))
            else:
                hits = A.even_sentence(m, sp)
                assert len(hits) == 1, (m, sp, hits)
                na = A.even_row(env, m, sp, opt)
                t = B.even_terms(env, m, sp, opt)
                assert na == t['number'], (m, sp, na, t)
            t['split'], t['sentence'], t['takes'] = sp, hits[0], frozenset(env.log)
            rows.append(t)
        env.size = None
        big = max(r['number'] for r in rows)
        r = dict(m=m, nrows=len(rows), big=big, bigrows=[x['split'] for x in rows if x['number'] == big])
        if m % 2:
            osr = max(x['os'] for x in rows)
            r['osrule'] = osr
            r['osrows'] = [x['split'] for x in rows if x['os'] == osr]
            r['osrule_noO7'] = max(x['os_noO7'] for x in rows)
            r['osrows_noO7'] = [x['split'] for x in rows if x['os_noO7'] == r['osrule_noO7']]
            if m < start:
                assert big >= env.bd[m] or not check_exact   # the rules are not below the exact value of the "Given"
                if osvariant == 'rule' or (osvariant == 'given13' and m >= 15):
                    env.osd[m] = min(osr, env.bd[m])     # the rule's number beside the b(m) of the "Given"
                elif m <= 21:
                    env.osd[m] = min(inp['os'][m], osr) if osvariant == 'smaller' else inp['os'][m]
                else:
                    env.osd[m] = min(osr, env.bd[m])
            else:
                env.bd[m] = big
                env.osd[m] = min(osr, big)
            r['b'], r['os'], r['NU'] = env.bd[m], env.osd[m], env.NUd[m]
        else:
            r['X'] = Z(m) + big
            r['Z'] = Z(m)
            r['NP'] = env.NPd[m]
            if m >= start:
                env.bd[m] = r['X']
            r['b'] = env.bd[m]
            r['limit'] = limit(m)
            r['closes'] = (r['X'] * r['X'] * m < 4 ** m)
        if keep_rows:
            r['rows'] = rows
        res[m] = r
    return res, env
