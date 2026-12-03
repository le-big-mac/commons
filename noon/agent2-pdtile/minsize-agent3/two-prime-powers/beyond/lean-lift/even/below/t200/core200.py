# core200.py -- the recursion size after size, with the guard against circles, the cover check and the two row functions.
import time, gzip, io
from math import comb, isqrt
import rowsa200 as A
import rowsb200 as Bf

ALL_ON = {'D': True, 'R4p': True, 'R6pp': True, 'O7': True}


class Sw:
    def __init__(self, opt):
        self.d, self.r4p, self.r6pp, self.o7 = opt['D'], opt['R4p'], opt['R6pp'], opt['O7']


def Z(r):
    return comb(r, r // 2) if r % 2 == 0 else 0


def splits(n):
    """Every first split of n: the partitions of n into one, two or three parts, in falling order."""
    out = [(n,)]
    for c in range(1, n // 2 + 1):
        out.append((n - c, c))
    for e in range(1, n // 3 + 1):
        for c in range(e, (n - e) // 2 + 1):
            out.append((n - c - e, c, e))
    return out


def cover_even(sp):
    """The six sentences of the clause (Cover) of R's Statement 4; returns the list of those that apply."""
    k = len(sp)
    ev = [c for c in sp if c % 2 == 0]
    od = [c for c in sp if c % 2 == 1]
    hit = []
    if k == 1 or (k == 2 and 1 in sp):
        hit.append(1)                                   # (m) and (m-1,1) under (R1)
    if k == 2 and len(ev) == 2:
        hit.append(2)                                   # two classes of even sizes under (R1) and (R2)
    if k == 2 and len(od) == 2 and min(od) >= 3:
        hit.append(3)                                   # two classes of odd sizes, each of at least three: (R1), (R3)
    if k == 3 and len(ev) == 3:
        hit.append(4)                                   # three classes of even sizes: (R4), (R4'), (R2)
    if k == 3 and 1 in sp:
        hit.append(5)                                   # three classes of which one has one element: (R5)
    if k == 3 and len(ev) == 1 and len(od) == 2 and min(od) >= 3:
        hit.append(6)                                   # one even, two odd of at least three: (R6), (R6'')
    return hit


def cover_odd(sp):
    """Five sentences formed from R's "(O1) to (O5)": returns the list of those that apply."""
    k = len(sp)
    ev = [c for c in sp if c % 2 == 0]
    od = [c for c in sp if c % 2 == 1]
    hit = []
    if k == 1 or (k == 2 and 1 in sp):
        hit.append(1)                                   # (O1)
    if k == 2 and min(sp) >= 2:
        hit.append(2)                                   # (O2)
    if k == 3 and len(od) == 3 and min(od) >= 3:
        hit.append(3)                                   # (O3), every class of at least three
    if k == 3 and len(od) == 1 and od[0] >= 3:
        hit.append(4)                                   # (O4), the odd class of at least three
    if k == 3 and 1 in sp:
        hit.append(5)                                   # (O5): a class of one element
    return hit


LAB_EVEN = {1: 'R1', 2: 'R1+R2', 3: 'R1+R3', 4: 'R4+R2', 5: 'R5', 6: 'R6'}
LAB_ODD = {1: 'O1', 2: 'O2', 3: 'O3', 4: 'O4', 5: 'O5'}


class Hand:
    """Hands out b, os, NP, NU and refuses what the size at hand may not take."""

    def __init__(self):
        self.bv, self.osv, self.npv, self.nuv = {}, {}, {}, {}
        self.cur = None
        self.took = set()

    def b(self, r):
        assert r < self.cur, ('b of own or larger size', r, self.cur)
        self.took.add(('b', r))
        return self.bv[r]

    def os(self, r):
        assert r % 2 == 1 and r < self.cur, ('os of own or larger size', r, self.cur)
        self.took.add(('os', r))
        return self.osv[r]

    def NP(self, r):
        assert r % 2 == 0 and r <= self.cur, ('NP of a larger size', r, self.cur)
        self.took.add(('NP', r))
        return self.npv[r]

    def NU(self, r):
        if r % 2 == 0:
            return Z(r) + self.NP(r)
        assert r <= self.cur, ('NU of a larger size', r, self.cur)
        self.took.add(('NU', r))
        return self.nuv[r]


def xmax(m):
    """The largest integer X with X^2 * m < 4^m."""
    x = isqrt((4 ** m - 1) // m)
    assert x * x * m < 4 ** m and (x + 1) * (x + 1) * m >= 4 ** m
    return x


def share5(x, m):
    """X * sqrt(m) / 2^m rounded UP to five places, as an integer number of 1e-5 (integer arithmetic)."""
    num = x * x * m * 10 ** 10
    q = (num + 4 ** m - 1) // 4 ** m          # ceil(num / 4^m)
    k = isqrt(q - 1) + 1 if q >= 1 else 0     # least k with k^2 >= q
    assert k * k * 4 ** m >= num and (k == 0 or (k - 1) * (k - 1) * 4 ** m < num)
    return k


def fmt5(k):
    return '%d.%05d' % (k // 100000, k % 100000)


def form_odd(H, r, opt, both=True, rowsink=None, osonly=False):
    H.cur = r
    H.took = set()
    sw = Sw(opt)
    best = (-1, None, None)
    bestos = (-1, None, None)
    n = 0
    for sp in splits(r):
        hit = cover_odd(sp)
        assert len(hit) == 1, ('cover', sp, hit)
        row, osn = A.odd_row(sp, H, opt)
        lab = LAB_ODD[hit[0]]
        if both:
            lb, E, II, III, N, rowb, osb = Bf.odd_pieces(sp, H, sw)
            assert (rowb, osb) == (row, osn), ('A and B differ', sp, row, osn, rowb, osb)
            assert lb.startswith(lab), (sp, lb, lab)
            lab = lb
            if rowsink is not None:
                rowsink.append((r, sp, lab, E, II, III, N, row, osn))
        assert osn <= row
        n += 1
        if row > best[0]:
            best = (row, sp, lab)
        if osn > bestos[0]:
            bestos = (osn, sp, lab)
    return best, bestos, n, set(H.took)


def form_even(H, m, opt, both=True, rowsink=None):
    H.cur = m
    H.took = set()
    sw = Sw(opt)
    best = (-1, None, None)
    n = 0
    rows = []
    for sp in splits(m):
        hit = cover_even(sp)
        assert len(hit) == 1, ('cover', sp, hit)
        row = A.even_row(sp, H, opt)
        lab = LAB_EVEN[hit[0]]
        if both:
            lb, E, II, III, N, rowb = Bf.even_pieces(sp, H, sw)
            assert rowb == row, ('A and B differ', sp, row, rowb)
            assert lb == lab, (sp, lb, lab)
            if rowsink is not None:
                rowsink.append((m, sp, lab, E, II, III, N, row, Z(m) + row))
        n += 1
        rows.append((row, sp, lab))
        if row > best[0]:
            best = (row, sp, lab)
    return best, n, set(H.took), rows


def recursion(given, NPhigh, NUhigh, top, opt=ALL_ON, both=True, rowfile=None, start=18, check_lists=True, near=True,
              form='I', b24=None, override=None, osrule=(15, 17)):
    """given = (B, NP, NU, OS) of T24's "Given".  Statement (I) of T26: b(1..17), NP(2..24), NU(1..23), os(3..13)
    of it and no others; os(15), os(17) by (O6) with Remark O7; every size from `start` (18) to `top` by the rules.
    NPhigh: NP(m) for even m >= 26; NUhigh: NU(r) for odd r >= 25."""
    gB, gNP, gNU, gOS = given
    H = Hand()
    for r in range(1, 18):
        H.bv[r] = gB[r]
    for r in range(2, 25, 2):
        H.npv[r] = gNP[r]
    for r in range(1, 24, 2):
        H.nuv[r] = gNU[r]
    for r in range(3, 14, 2):
        if r not in osrule:
            H.osv[r] = gOS[r]
    for m in range(26, top + 1, 2):
        H.npv[m] = NPhigh[m]
    for r in range(25, top + 1, 2):
        H.nuv[r] = NUhigh[r]
    if override:
        for (kind, r), v in override.items():
            assert r <= 25
            (H.npv if kind == 'NP' else H.nuv)[r] = v
    res = {}
    took_given = set()
    # os(15), os(17): the rule, beside the b of the "Given"
    if form == 'I':
        for r in osrule:
            best, bestos, n, took = form_odd(H, r, opt, both=both)
            H.osv[r] = bestos[0]
            assert bestos[0] <= H.bv[r]
            res[('os', r)] = bestos
            took_given |= {(k, t) for k, t in took if not (k == 'os' and t > 13)}
    else:
        assert form == 'II' and start == 25 and b24 is not None
        for r in range(18, 24):
            H.bv[r] = gB[r]
        H.bv[24] = b24
        for r in range(15, 24, 2):
            best, bestos, n, took = form_odd(H, r, opt, both=both)
            H.osv[r] = min(bestos[0], gOS[r]) if r in gOS else bestos[0]
            assert H.osv[r] <= H.bv[r]
            res[('os', r)] = (H.osv[r], bestos[1], bestos[2])
    sink = [] if rowfile else None
    gz = io.TextIOWrapper(gzip.GzipFile(rowfile, 'wb', compresslevel=6, mtime=0), encoding='utf-8') if rowfile else None
    if gz:
        gz.write('size\tfirst split\trule\tequal sums (E)\tII other\tIII\tN\' or N\tthe row\'s number\t'
                 'even: Z + number; odd: the number of (O6)\tlargest row\tlargest os row\n')
    for s in range(start, top + 1):
        t0 = time.time()
        if sink is not None:
            sink.clear()
        if s % 2 == 1:
            best, bestos, n, took = form_odd(H, s, opt, both=both, rowsink=sink)
            H.bv[s] = best[0]
            H.osv[s] = bestos[0]
            assert bestos[0] <= best[0]
            res[s] = {'kind': 'odd', 'NU': H.nuv[s], 'b': best[0], 'brow': best[1], 'brule': best[2],
                      'os': bestos[0], 'osrow': bestos[1], 'osrule': bestos[2], 'rows': n}
            if check_lists:
                for kind, t in took:
                    if kind == 'NP':
                        assert t <= s - 1
                    elif kind == 'NU':
                        assert t <= s - 2 or t == s
                    elif kind == 'b':
                        assert t <= s - 2
                    else:
                        assert t in (s - 2, s - 4), (s, kind, t)
        else:
            best, n, took, rows = form_even(H, s, opt, both=both, rowsink=sink)
            x = Z(s) + best[0]
            H.bv[s] = x
            xm = xmax(s)
            d = {'kind': 'even', 'NP': H.npv[s], 'X': x, 'row': best[0], 'toprow': best[1], 'toprule': best[2],
                 'rows': n, 'closes': x * x * s < 4 ** s, 'xmax': xm}
            if near:
                d['near'] = sorted([(row, sp, lab) for row, sp, lab in rows if 100 * (Z(s) + row) >= 99 * xm], reverse=True)
                d['second'] = sorted(rows, reverse=True)[1]
            res[s] = d
            if check_lists:
                for kind, t in took:
                    if kind == 'NP':
                        assert t <= s
                    elif kind == 'NU':
                        assert t <= s - 1
                    elif kind == 'b':
                        assert t <= s - 2
                    else:
                        assert t <= s - 3, (s, kind, t)
        for kind, t in took:
            if (kind == 'b' and t <= 17) or (kind == 'NP' and t <= 24) or (kind == 'NU' and t <= 23) or (kind == 'os' and t <= 13):
                took_given.add((kind, t))
        if gz:
            for (sz, sp, lab, E, II, III, N, row, last) in sink:
                gz.write('%d\t(%s)\t%s\t%d\t%d\t%d\t%d\t%d\t%d\t%s\t%s\n' % (
                    sz, ','.join(map(str, sp)), lab, E, II, III, N, row, last,
                    'largest' if sp == best[1] else '',
                    'largest os' if (s % 2 == 1 and sp == bestos[1]) else ''))
        res[s]['secs'] = time.time() - t0
    if gz:
        gz.close()
    res['took_given'] = took_given
    res['H'] = H
    return res
