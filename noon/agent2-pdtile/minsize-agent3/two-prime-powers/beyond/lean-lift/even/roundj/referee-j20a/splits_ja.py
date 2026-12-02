# Referee j20a.  (1) the first splits of twenty elements from the definition; (2) T20's table parsed from its
# final text; (3) the Rules (R0)-(R6) of T20 as I read them in its final text, with the numbers of the "Given"
# of Theorem A20 parsed from that text; (4) which numbers for fewer elements each closed row needs.
import re, random, itertools, sys
from math import comb
EV = '/home/agent3/lean/lift-check/even/'
T20 = EV + 'round20/t20/result.final.md'
M_EL = 20
GOAL = 34434

# ---------- (1) first splits from the definition
def first_split(B, n):
    """sizes of the classes of B modulo 3^j for the least j (3^j | n) at which B meets more than one class;
    (len(B),) if no power of 3 dividing n parts B."""
    j = 1
    while n % (3 ** j) == 0:
        q = 3 ** j
        cl = {}
        for b in B:
            cl[b % q] = cl.get(b % q, 0) + 1
        if len(cl) > 1:
            return tuple(sorted(cl.values(), reverse=True))
        j += 1
    return (len(B),)

def partitions_upto3(m):
    out = [(m,)]
    for a in range(m - 1, 0, -1):
        b = m - a
        if a >= b:
            out.append((a, b))
    for a in range(m, 0, -1):
        for b in range(a, 0, -1):
            c = m - a - b
            if 1 <= c <= b:
                out.append((a, b, c))
    return out

PARTS = partitions_upto3(M_EL)
assert len(PARTS) == len(set(PARTS))
n1 = sum(1 for p in PARTS if len(p) == 1); n2 = sum(1 for p in PARTS if len(p) == 2); n3 = sum(1 for p in PARTS if len(p) == 3)
print('partitions of 20 into 1, 2, 3 parts: %d + %d + %d = %d' % (n1, n2, n3, len(PARTS)))

met = set()
tried = 0
# (a) every vector of class sizes at level j = 1, 2, 3, on moduli 27*k (k prime to 3) : a copies of 0, b of 3^(j-1), c of 2*3^(j-1), then scattered
rng = random.Random(20261202)
for j in (1, 2, 3):
    for a in range(0, M_EL + 1):
        for b in range(0, M_EL + 1 - a):
            c = M_EL - a - b
            for (n, k) in ((27, 1), (135, 5), (2835, 105), (81 * 7, 7)):
                step = 3 ** (j - 1)
                B = []
                base = rng.randrange(n)
                for t, cnt in enumerate((a, b, c)):
                    for _ in range(cnt):
                        # same class modulo 3^(j-1), class t modulo 3^j, anything above
                        x = base % step + t * step + (3 ** j) * rng.randrange(n // (3 ** j))
                        B.append(x % n)
                fs = first_split(B, n)
                tried += 1
                sizes = tuple(sorted([s for s in (a, b, c) if s > 0], reverse=True))
                if len(sizes) > 1:
                    assert fs == sizes, (fs, sizes, j, n)
                met.add(fs)
# (b) multisets that no power of 3 dividing n parts: moduli prime to 3, and one class modulo the full power of 3
unparted = 0
for n in (1, 5, 35, 1001, 385):
    B = [rng.randrange(n) for _ in range(M_EL)]
    fs = first_split(B, n); tried += 1; unparted += 1
    assert fs == (20,), fs
    met.add(fs)
for (n, p3) in ((2835, 81), (14175, 81), (45, 9), (3, 3)):
    r = rng.randrange(p3)
    B = [(r + p3 * rng.randrange(n // p3)) % n for _ in range(M_EL)]
    fs = first_split(B, n); tried += 1; unparted += 1
    assert fs == (20,), fs
    met.add(fs)
# (c) random multisets on several moduli
for n in (3, 9, 27, 81, 15, 45, 105, 315, 945, 2835, 14175, 4725, 8505, 93555, 243, 21, 63, 35, 7):
    for _ in range(3000):
        B = [rng.randrange(n) for _ in range(M_EL)]
        fs = first_split(B, n); tried += 1
        assert sum(fs) == M_EL and 1 <= len(fs) <= 3
        met.add(fs)
print('multisets tried: %d (of them %d that no power of 3 dividing n parts: all (20,)); first splits met: %d' % (tried, unparted, len(met)))
assert met == set(PARTS), (sorted(met ^ set(PARTS)))
print('ASSERTED: the first splits met are exactly the %d partitions of 20 into one, two or three parts' % len(PARTS))

# ---------- (2) T20's table, parsed
raw = open(T20, encoding='utf-8').read().split('\n')
hdr = [i for i, l in enumerate(raw) if l.startswith('| 3-split |')]
assert len(hdr) == 1, hdr
rows = {}
order = []
i = hdr[0] + 2
while raw[i].startswith('|'):
    cells = [c.strip() for c in raw[i].strip().strip('|').split('|')]
    key = tuple(int(x) for x in re.findall(r'\d+', cells[0]))
    assert key not in rows
    rows[key] = cells
    order.append(key)
    i += 1
print('rows of the table of Theorem A20 (final text): %d' % len(rows))
assert set(rows) == set(PARTS), sorted(set(rows) ^ set(PARTS))
print('ASSERTED: the rows of the table are exactly the 44 first splits (no row twice)')

def nums(cell):
    # returns (rules_alone, as_returned, with_section_sign) for a cell like "37050; 33786 †; 33778 §"
    parts = [p.strip() for p in cell.split(';')]
    base = None; dag = None; sec = None
    for p in parts:
        m = re.match(r'^(\d+)', p)
        if not m:
            continue
        v = int(m.group(1))
        if '§' in p:
            sec = v
        elif '†' in p:
            dag = v
        else:
            base = v
    return base, dag, sec

table = {}
for key in order:
    c = rows[key]
    E = nums(c[1]); II = nums(c[2]); III = nums(c[3]); NP_ = nums(c[4]); ROW = nums(c[5]); TOT = nums(c[6])
    last = c[7]
    first_status = last.split(';')[0]
    ret_closed = ('closed' in first_status) and ('open' not in first_status)
    table[key] = dict(E=E, II=II, III=III, N=NP_, row=ROW, tot=TOT, last=last, ret_closed=ret_closed)

def as_returned(t):  # number of the theorem as returned: the number with † if there is one, else the first
    return t[1] if t[1] is not None else t[0]

closed_ret = [k for k in order if table[k]['ret_closed']]
open_ret = [k for k in order if not table[k]['ret_closed']]
print('as returned, by the last column: closed %d, open %d: %s' % (len(closed_ret), len(open_ret), ', '.join('%s: %d' % (str(k).replace(' ', ''), as_returned(table[k]['row'])) for k in open_ret)))
for k in order:
    v = as_returned(table[k]['row'])
    assert (v <= GOAL) == table[k]['ret_closed'], (k, v)
    # the row is the sum of its columns (as returned)
    s = as_returned(table[k]['E']) + as_returned(table[k]['II']) + as_returned(table[k]['III']) + as_returned(table[k]['N'])
    assert s == v, (k, s, v)
    # the column row + 184756 as printed: which number is it?
    tv = table[k]['tot'][0]
    assert tv == v + 184756, (k, tv, v)
print('ASSERTED for all 44 rows: the word closed/open of the last column agrees with "row <= 34434" for the number as returned; the number as returned is the sum of its four columns; the first number of the column "row + 184756" is the number as returned + 184756')
big = sorted(closed_ret, key=lambda k: -as_returned(table[k]['row']))[:5]
print('largest closed rows as returned: ' + ', '.join('%s: %d' % (str(k).replace(' ', ''), as_returned(table[k]['row'])) for k in big))

# ---------- (3) the numbers of the "Given" of Theorem A20, parsed
txt = ' '.join(raw)
txt = re.sub(r'\s+', ' ', txt)
g = txt[txt.index('**Theorem A20 (the table).**'):]
g = g[:g.index('For every multiset B of twenty elements on an odd modulus')]
def take(name, pat):
    m = re.search(pat, g)
    assert m, name
    return [int(x) for x in m.group(1).split(', ')]
Ov = take('O', r'O\(r\) = ([\d, ]+) for r = 1, …, 18')
NPv = take('NP', r'NP\(r\) = ([\d, ]+) for r = 2, 4, …, 18')
NUv = take('NU', r'NU\(r\) = ([\d, ]+) for r = 1, 3, …, 19')
OSv = take('os', r'os\(r\) = ([\d, ]+) for r = 3, 5, …, 15')
assert len(Ov) == 18 and len(NPv) == 9 and len(NUv) == 10 and len(OSv) == 7
O0 = {r: Ov[r - 1] for r in range(1, 19)}
NP0 = {r: NPv[r // 2 - 1] for r in range(2, 19, 2)}
NU0 = {r: NUv[(r - 1) // 2] for r in range(1, 20, 2)}
OS0 = {r: OSv[(r - 3) // 2] for r in range(3, 16, 2)}
print('parsed: O', O0); print('parsed: NP', NP0); print('parsed: NUodd', NU0); print('parsed: os', OS0)
# beta(r) from O(r): for even r (Z(r)+O(r))/2^r ; for odd r O(r)/2^r -- against the values that the round's brief states
from fractions import Fraction
brief_beta = {12: Fraction(539, 2048), 13: Fraction(315, 2048), 14: Fraction(2023, 8192), 15: Fraction(2327, 16384), 16: Fraction(7609, 32768), 17: Fraction(8697, 65536), 18: Fraction(14401, 65536), 9: Fraction(3, 16), 10: Fraction(73, 256), 11: Fraction(43, 256)}
def Z(r): return comb(r, r // 2) if r % 2 == 0 else 0
def Mx(r): return comb(r, r // 2)
for r, bv in sorted(brief_beta.items()):
    mine = Fraction(Z(r) + O0[r], 2 ** r)
    assert mine == bv, (r, mine, bv)
print('ASSERTED: (Z(r) + O(r))/2^r is the value of the titles/briefs for r = 9, ..., 18 (titles of N1, T12..T17 read by me; 18 from the brief)')

LEMMA_III = {(17, 3): 30688, (15, 5): 24428, (12, 6, 2): 7408, (10, 8, 2): 7008, (8, 6, 6): 5120, (10, 6, 4): 6 * 976, (8, 8, 4): 6 * 816}
NPRIME = 2178
INF = 10 ** 12

def rules_row(key, O, NP, NUodd, OS, use_lemma=True):
    def NU(r):
        if r % 2 == 1:
            return NUodd[r]
        return Z(r) + NP[r]
    def osf(r):
        return OS.get(r, O[r])   # no lemma: every bad signing counted
    def PP(a, b):
        return O[a] * O[b] - (O[a] - osf(a)) * (O[b] - osf(b)) // 2
    E = 0; II = 0; III = 0
    if len(key) == 1 or key == (19, 1):
        pass
    elif len(key) == 2:
        a, b = key
        if a % 2 == 0:
            III = (Z(a) + O[a]) * (Z(b) + O[b]) - Z(a) * Z(b)
        else:
            III = PP(a, b)
    else:
        if 1 in key:
            # (R5): (a, b, 1); (18,1,1) has a = 18, b = 1
            rest = list(key); rest.remove(1)
            a, b = rest
            II = 2 * NU(a + 1) * NU(b + 1) // 4   # a count: the floor of the bound
            III = 0
        elif all(x % 2 == 0 for x in key):
            x, y, z = key
            E = sum(comb(x, (x + s) // 2) * comb(y, (y + s) // 2) * comb(z, (z + s) // 2) for s in range(-20, 21) if s != 0 and s % 2 == 0 and abs(s) <= min(x, y, z))
            def tu(x, y, z):
                t = NP[x + y] * NP[x + z] // 2
                u = min(t, NP[x + y] * Mx(z), NP[x + z] * Mx(y))
                return t, u
            tX, uX = tu(x, y, z); tY, uY = tu(y, x, z); tZ, uZ = tu(z, x, y)
            II = min(tX + tY + tZ, uX + uY + uZ + min(tX, tY, tZ))
            III = 1
            for r in key:
                III *= (Z(r) + O[r])
            III -= Z(x) * Z(y) * Z(z)
        else:
            ev = [r for r in key if r % 2 == 0]; od = [r for r in key if r % 2 == 1]
            assert len(ev) == 1 and len(od) == 2 and min(od) >= 3
            x = ev[0]
            best = None
            for (y, z) in ((od[0], od[1]), (od[1], od[0])):
                v = NU(x + y) * min(Fraction(NU(x + z), 2), Mx(z) + Fraction(NP[y + z], 2), 2 ** z)
                best = v if best is None else min(best, v)
            II = best.numerator // best.denominator   # a count: the floor of the bound
            y, z = od
            III = Z(x) * PP(y, z) + O[x] * O[y] * O[z]
    if use_lemma and key in LEMMA_III:
        III = min(III, LEMMA_III[key])
    return E, II, III, NPRIME, E + II + III + NPRIME

bad = 0
for k in order:
    alone = rules_row(k, O0, NP0, NU0, OS0, use_lemma=False)
    withl = rules_row(k, O0, NP0, NU0, OS0, use_lemma=True)
    t = table[k]
    printed_alone = (t['E'][0], t['II'][0], t['III'][0], t['N'][0], t['row'][0])
    printed_ret = tuple(as_returned(t[c]) for c in ('E', 'II', 'III', 'N', 'row'))
    if alone != printed_alone or withl != printed_ret:
        bad += 1
        print('DIFFERS', k, 'mine alone', alone, 'printed', printed_alone, '| mine with lemma', withl, 'printed', printed_ret)
print('my Rules against the table (five columns, by the Rules alone and as returned): rows that differ: %d of %d' % (bad, len(order)))
assert bad == 0
n_alone_closed = sum(1 for k in order if rules_row(k, O0, NP0, NU0, OS0, use_lemma=False)[4] <= GOAL)
print('closed by the Rules alone with 2178: %d; as returned: %d' % (n_alone_closed, len(closed_ret)))
assert rules_row((18, 2), O0, NP0, NU0, OS0)[4] == 2 * 8984 + 2178 == 20146

# ---------- (4) which numbers for fewer elements each closed row needs
def all_rows(O, NP, NU, OS):
    return {k: rules_row(k, O, NP, NU, OS)[4] for k in order}
base = all_rows(O0, NP0, NU0, OS0)

def study(label, setter, value0, hi_cap=10 ** 7):
    # rows whose number changes when the number goes up by 1, down by 1, or to "no bound" (very large)
    up = setter(value0 + 1); dn = setter(max(0, value0 - 1)); inf = setter(INF)
    ch_up = [k for k in order if up[k] != base[k]]
    ch_dn = [k for k in order if dn[k] != base[k]]
    ch_inf = [k for k in order if inf[k] != base[k]]
    # largest value at which all 39 closed rows stay closed (the row lemmas' numbers held fixed)
    lo, hi = value0, hi_cap
    ok = lambda v: all(setter(v)[k] <= GOAL for k in closed_ret)
    if ok(hi):
        thr = 'any (tried up to %d)' % hi
    else:
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if ok(mid):
                lo = mid
            else:
                hi = mid - 1
        thr = str(lo)
    f = lambda L: ', '.join(str(k).replace(' ', '') + ('' if k in closed_ret else '[open]') for k in L) or 'none'
    print('%-14s = %-6d rows that change if it is raised by 1: %s | if lowered by 1: %s | if there is no bound: %s | all 39 closed rows stay closed while it is at most: %s' % (label, value0, f(ch_up), f(ch_dn), f(ch_inf), thr))
    return ch_up, ch_dn, ch_inf, thr

print()
print('--- sensitivity (my program; the row lemmas 30688, 24428, 7408, 7008 held fixed)')
def setO(r):
    return lambda v: all_rows({**O0, r: v}, NP0, NU0, OS0)
def setNP(r):
    return lambda v: all_rows(O0, {**NP0, r: v}, NU0, OS0)
def setNU(r):
    return lambda v: all_rows(O0, NP0, {**NU0, r: v}, OS0)
def setOS(r):
    return lambda v: all_rows(O0, NP0, NU0, {**OS0, r: v})
res = {}
for r in range(2, 19):
    res[('O', r)] = study('O(%d)' % r, setO(r), O0[r])
for r in range(10, 19, 2):
    res[('NP', r)] = study('NP(%d)' % r, setNP(r), NP0[r])
for r in range(7, 20, 2):
    res[('NU', r)] = study('NU(%d)' % r, setNU(r), NU0[r])
for r in range(5, 16, 2):
    res[('os', r)] = study('os(%d)' % r, setOS(r), OS0[r])

# the clauses of the text, asserted
u, d, inf, thr = res[('O', 18)]
assert u == [(18, 2)] and d == [(18, 2)] and inf == [(18, 2)] and thr == '16128'
print('ASSERTED: O(18) changes the row (18,2) and no other row, in each of the three senses; all closed rows stay closed while O(18) <= 16128')
assert 2 * 16128 + 2178 == 34434 and 2 * 9278 + 2178 == 20734 and 2 * 9772 + 2178 <= GOAL
print('2*16128 + 2178 = %d; 2*9278 + 2178 = %d; 2*9772 + 2178 = %d' % (2 * 16128 + 2178, 2 * 9278 + 2178, 2 * 9772 + 2178))
u, d, inf, thr = res[('NP', 18)]
print('NP(18): raised: %s; lowered: %s; no bound: %s' % (u, d, inf))
# in which closed rows does NP(18) stand in the FORMULA of the Rules at all?
formal = []
for k in order:
    if len(k) == 3:
        if 1 in k:
            rest = list(k); rest.remove(1)
            if any((a + 1) == 18 for a in rest):
                formal.append(k)
        elif all(x % 2 == 0 for x in k):
            x, y, z = k
            if 18 in (x + y, x + z, y + z):
                formal.append(k)
        else:
            od = [r for r in k if r % 2 == 1]; ev = [r for r in k if r % 2 == 0]
            if sum(od) == 18 or any(ev[0] + o == 18 for o in od):
                formal.append(k)
print('rows in whose Rule a bound for EIGHTEEN elements stands by the formula ((R4): NP(18); (R5), (R6): NU(18) = Z(18) + NP(18) or NP(18)): ' + ', '.join(str(k).replace(' ', '') + ('' if k in closed_ret else '[open]') for k in formal))
print('O(18) by formula: rows with a class of 18 under (R2): (18,2) only; (18,1,1) is (R5) with NU(19), NU(2)')
