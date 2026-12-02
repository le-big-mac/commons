# Referee j22a: first splits of twenty-two elements from the definition, T22's table parsed
# from its final text, the Rules (R1) to (R6) with (R4') formed again, and the two joined
# values replaced.  Integers only.
import re, sys, random
from math import comb
from itertools import combinations

T22 = '/home/agent3/lean/lift-check/even/round22/t22/result.final.md'
M = 22

# ---------- 1. first splits from the definition -------------------------------------
def first_split(B, n):
    """sizes of the classes modulo 3^j at the least j (3^j | n) where B meets more than
    one class; (len(B),) if no power of 3 dividing n parts B"""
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

# the lists that CAN occur: in one class modulo 3^(j-1) there are three classes modulo 3^j
cand = set([(M,)])
for a in range(1, M):
    for b in range(1, M):
        if a + b == M:
            cand.add(tuple(sorted((a, b), reverse=True)))
        for c in range(1, M):
            if a + b + c == M:
                cand.add(tuple(sorted((a, b, c), reverse=True)))
cand = sorted(cand, key=lambda t: (len(t), [-x for x in t]))
print('candidate first splits of', M, 'elements (one, two or three parts):', len(cand))

# each candidate built as a first split at the levels 1, 2, 4 of 3, on moduli with other primes,
# and random multisets: every first split met is a candidate
rng = random.Random(22)
built = 0
for sp in cand:
    for (lev, rest) in ((1, 35), (2, 5), (4, 7), (3, 1), (5, 385)):
        n = 3 ** (lev + 1) * rest if lev < 5 else 3 ** 5 * rest
        q = 3 ** lev
        base = rng.randrange(3 ** (lev - 1))
        B = []
        if len(sp) == 1:
            # all in one class modulo the full power of 3
            full = 1
            while n % (full * 3) == 0:
                full *= 3
            r = rng.randrange(full)
            B = [(r + full * rng.randrange(n // full)) % n for _ in range(M)]
        else:
            for t, size in enumerate(sp):
                for _ in range(size):
                    B.append((base + 3 ** (lev - 1) * t + q * rng.randrange(n // q)) % n)
        got = first_split(B, n)
        assert got == sp, (sp, lev, n, got)
        built += 1
print('built as first splits at five levels each:', built, 'multisets, all with the list meant')
met = set()
cnt = 0
for n in (9, 27, 45, 81, 105, 135, 243, 315, 945, 2835, 8505, 93555, 35, 385, 1001, 3, 15):
    for _ in range(4000):
        k = rng.choice((1, 1, 2, 3))
        if k == 1:
            B = [rng.randrange(n) for _ in range(M)]
        else:
            vals = [rng.randrange(n) for _ in range(rng.randrange(2, 6))]
            B = [rng.choice(vals) if rng.random() < 0.8 else rng.randrange(n) for _ in range(M)]
        sp = first_split(B, n)
        assert sp in cand, (sp, n)
        if n % 3:
            assert sp == (M,)
        met.add(sp); cnt += 1
print('random multisets:', cnt, '; first splits met:', len(met), '; none outside the candidates;',
      'on moduli prime to 3 always', (M,))

# ---------- 2. T22's table parsed ----------------------------------------------------
txt = open(T22, encoding='utf-8').read()
lines = txt.split('\n')
start = [i for i, l in enumerate(lines) if l.startswith('| 3-split | equal sums |')]
assert len(start) == 1, start
rows = {}
order = []
i = start[0] + 2
while lines[i].startswith('|'):
    cells = [c.strip() for c in lines[i].strip().strip('|').split('|')]
    sp = tuple(int(x) for x in re.findall(r'\d+', cells[0]))
    def nums(c):
        return [int(x) for x in re.findall(r'\d+', c.split('†')[0] + (' ' if '†' in c else ''))]
    def two(c):
        # "a; b †" -> (a, b) ; "a" -> (a, a)
        v = [int(x) for x in re.findall(r'\d+', c)]
        return (v[0], v[-1])
    rows[sp] = dict(E=two(cells[1]), II=two(cells[2]), III=two(cells[3]), N=two(cells[4]),
                    row=two(cells[5]), tot=two(cells[6]), word=cells[7])
    order.append(sp)
    i += 1
print('rows parsed from T22 table:', len(rows))
assert len(rows) == len(order)
print('rows of the table == candidate first splits:', set(rows) == set(cand),
      '; in table not candidates:', sorted(set(rows) - set(cand)), '; candidates not in table:', sorted(set(cand) - set(rows)))
closed = [sp for sp in order if rows[sp]['word'].startswith('closed')]
opn = [sp for sp in order if 'open' in rows[sp]['word']]
print('closed by the table words:', len(closed), '; open:', len(opn), opn)
for sp in order:
    r = rows[sp]
    # the row's second number is the one that the theorem states; row + 705432; closed iff <= 131498
    assert r['row'][1] == r['E'][1] + r['II'][1] + r['III'][1] + r['N'][1], sp
    assert r['row'][0] == r['E'][0] + r['II'][0] + r['III'][0] + r['N'][0], sp
    assert r['tot'][0] == r['row'][1] + 705432, sp
    assert (r['row'][1] <= 131498) == r['word'].startswith('closed'), sp
    m = re.search(r'\((\d+) (to spare|above)\)', r['word'])
    assert m and int(m.group(1)) == abs(131498 - r['row'][1]), sp
print('every row: columns add up to "row" (both numbers), "row + 705432" right, closed iff row <= 131498, margin right')
big = sorted(((rows[sp]['row'][1], sp) for sp in closed), reverse=True)[:5]
print('largest closed rows:', big)
print('705432 == C(22,11):', comb(22, 11) == 705432, '; 836930 - 705432 =', 836930 - 705432, '; 2^22 =', 2 ** 22)

# ---------- 3. the Rules formed again -------------------------------------------------
g = [l for l in lines if l.startswith('**12. Theorem A22')]
assert len(g) == 1
G = g[0]
def cut(name, pat):
    m = re.search(pat, G)
    assert m, name
    return [int(x) for x in re.findall(r'\d+', m.group(1))]
Ol = cut('O', r'O\(r\) = ([0-9, ]+) for r = 1, …, 20')
NPl = cut('NP', r'NP\(r\) = ([0-9, ]+) for r = 2, 4, …, 20')
NUl = cut('NU', r'NU\(r\) = ([0-9, ]+) for r = 1, 3, …, 21')
assert len(Ol) == 20 and len(NPl) == 10 and len(NUl) == 11
gv = [l for l in lines if l.startswith('**Given** (by name and place')]
assert len(gv) == 1
m = re.search(r'os\(r\) = ([0-9, ]+) for r = 3, 5, …, 15', gv[0]); assert m
osl = [int(x) for x in re.findall(r'\d+', m.group(1))]
assert len(osl) == 7
m = re.search(r'os\(17\) = (\d+), os\(19\) = (\d+)', gv[0]); assert m
base = dict(
    O={r: Ol[r - 1] for r in range(1, 21)},
    NP={r: NPl[r // 2 - 1] for r in range(2, 21, 2)},
    NUo={r: NUl[(r - 1) // 2] for r in range(1, 22, 2)},
    os={**{r: osl[(r - 3) // 2] for r in range(3, 16, 2)}, 17: int(m.group(1)), 19: int(m.group(2)), 1: 0},
    NB=8206)
print('O(18), O(20) cut from the "Given":', base['O'][18], base['O'][20], '; os:', base['os'])

def Z(r): return comb(r, r // 2) if r % 2 == 0 else 0
def Mx(r): return comb(r, r // 2)

class Used(dict):
    """a dict that records which keys were read"""
    def __init__(self, d, tag, log):
        super().__init__(d); self.tag = tag; self.log = log
    def __getitem__(self, k):
        self.log.add((self.tag, k)); return super().__getitem__(k)

def table(par):
    out = {}; used = {}
    for sp in cand:
        log = set()
        O = Used(par['O'], 'O', log); NP = Used(par['NP'], 'NP', log)
        NUo = Used(par['NUo'], 'NU', log); os_ = Used(par['os'], 'os', log)
        def NU(r):
            return NUo[r] if r % 2 else Z(r) + NP[r]
        def PP(a, c):
            v = (O[a] - os_[a]) * (O[c] - os_[c])
            assert v % 2 == 0
            return O[a] * O[c] - v // 2
        E = II = III = 0
        if sp == (22,) or sp == (21, 1):
            pass                                             # (R1)
        elif len(sp) == 2:
            a, c = sp
            if a % 2 == 0:                                   # (R2), two even classes
                III = (Z(a) + O[a]) * (Z(c) + O[c]) - Z(a) * Z(c)
            else:                                            # (R3)
                III = PP(a, c)
        else:
            if sp[2] == 1:                                   # (R5)
                a, c = sp[0], sp[1]
                v = NU(a + 1) * NU(c + 1)
                assert v % 2 == 0
                II = v // 2
            elif all(x % 2 == 0 for x in sp):                # (R2), (R4), (R4')
                x, y, z = sp
                p = 1; q = 1
                for r in sp:
                    p *= Z(r) + O[r]; q *= Z(r)
                III = p - q
                E = sum(comb(x, (x + s) // 2) * comb(y, (y + s) // 2) * comb(z, (z + s) // 2)
                        for s in range(-22, 23, 2) if s != 0 and abs(s) <= z)
                def tu(c, a, b):
                    t2 = NP[c + a] * NP[c + b]
                    assert t2 % 2 == 0
                    t = t2 // 2
                    u = min(t, NP[c + a] * Mx(b), NP[c + b] * Mx(a))
                    return t, u
                tX, uX = tu(x, y, z); tY, uY = tu(y, x, z); tZ, uZ = tu(z, x, y)
                r4 = min(tX + tY + tZ, uX + uY + uZ + min(tX, tY, tZ))
                r4p = min(tX + uY + uZ, tY + uX + uZ, tZ + uX + uY)
                II = (r4, min(r4, r4p))
            else:                                            # (R6): one even class, two odd >= 3
                ev = [r for r in sp if r % 2 == 0]; od = [r for r in sp if r % 2]
                assert len(ev) == 1 and len(od) == 2 and min(od) >= 3
                x = ev[0]
                best = None
                for (y, z) in ((od[0], od[1]), (od[1], od[0])):
                    v = [NU(x + z), 2 * Mx(z) + NP[y + z], 2 * 2 ** z]      # doubled
                    w = NU(x + y) * min(v)
                    assert w % 2 == 0
                    w //= 2
                    best = w if best is None else min(best, w)
                II = best
                III = Z(x) * PP(od[0], od[1]) + O[x] * O[od[0]] * O[od[1]]
        out[sp] = (E, II, III)
        used[sp] = log
    return out, used

mine, used = table(base)
diffs = 0
for sp in order:
    E, II, III = mine[sp]; r = rows[sp]
    II4, II4p = II if isinstance(II, tuple) else (II, II)
    ok = (E == r['E'][0] == r['E'][1]) and (II4p == r['II'][0] == r['II'][1]) and (III == r['III'][0])
    rowmine = E + II4p + III + base['NB']
    ok = ok and rowmine == r['row'][0]
    if not ok:
        diffs += 1
        print('  DIFFERENCE', sp, 'mine', (E, II, III, rowmine), 'table', r)
print('my Rules against the table (columns E, II other, III first number, row first number), 52 rows: differences:', diffs)
byrules = [sp for sp in order if rows[sp]['row'][0] <= 131498]
print('closed by the Rules alone with 8206:', len(byrules), '; closed only with a lemma:',
      [sp for sp in closed if sp not in byrules])
# (R4) alone in the five rows
for sp in order:
    II = mine[sp][1]
    if isinstance(II, tuple) and II[0] != II[1]:
        print('  (R4) alone / with (R4\'):', sp, II, '; row second number with (R4) alone:', rows[sp]['row'][1] - II[1] + II[0])

# which rows read O(18), O(20), and other numbers for 18 to 21 elements
for key in (('O', 18), ('O', 20), ('O', 19), ('NP', 18), ('NP', 20), ('NU', 19), ('NU', 21), ('os', 19), ('os', 17), ('O', 17), ('O', 16)):
    print('  rows whose Rules read', key, ':', [sp for sp in order if key in used[sp]])

# raise each of the two alone and form the table again
def with_val(key, r, v):
    par = {k: (dict(d) if isinstance(d, dict) else d) for k, d in base.items()}
    par[key][r] = v
    return table(par)[0]
for (r, v, name) in ((18, 9278, "T18's 9278"), (20, 35538, "T20's 35538"), (18, 9772, 'T18 as returned 9772'), (20, 35558, 'T20 as returned 35558')):
    new = with_val('O', r, v)
    ch = []
    for sp in order:
        if new[sp] != mine[sp]:
            E, II, III = new[sp]
            II = II[1] if isinstance(II, tuple) else II
            rowv = E + II + III + base['NB']
            # where the table's second number is a lemma's, the Rules number does not carry the row
            lem = rows[sp]['row'][0] != rows[sp]['row'][1]
            ch.append((sp, rowv, 'closed' if rowv <= 131498 else 'open', 'lemma row' if lem else ''))
    print('  O(%d) = %d (%s): rows that change:' % (r, v, name), ch)
# thresholds
for r, sp in ((18, (18, 4)), (20, (20, 2))):
    v = base['O'][r]
    while True:
        new = with_val('O', r, v + 2)
        E, II, III = new[sp]
        if E + II + III + base['NB'] > 131498:
            break
        v += 2
    print('  row', sp, 'stays closed while O(%d) <=' % r, v, '; that is b(%d) <=' % r, v + Z(r))
print('sums of Remark B: 2*35538+8206 =', 2 * 35538 + 8206, '; 6*9278+8206 =', 6 * 9278 + 8206,
      '; 87516+4356+4*9278+8206 =', 87516 + 4356 + 4 * 9278 + 8206, '; 48620+9278 =', 48620 + 9278,
      '; Z(18)+8984 =', Z(18) + 8984, '; Z(20)+34434 =', Z(20) + 34434)
print('|E| of the six open rows by my sum:', {sp: mine[sp][0] for sp in opn})
