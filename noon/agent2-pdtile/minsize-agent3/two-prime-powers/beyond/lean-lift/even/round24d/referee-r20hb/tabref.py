"""Referee's own arithmetic for Statements 4 to 7 of the text R20h (written from the statements of the texts,
not from the author's or the planner's programs).  It recomputes every number of the three tables of part 1 and
compares each with the number that stands in the text as returned (parsed from the text's own tables).
usage: tabref.py TEXT"""
import sys, re
from math import comb
from itertools import product

TEXT = sys.argv[1]
REC = 501954
TT = 2 * comb(20, 11)
assert TT == 335920

def C(r, w):
    if r < 0 or (r + w) % 2 or abs(w) > r: return 0
    return comb(r, (r + w) // 2)

def pfive(s):
    return sum(__import__('math').prod(C(t, w) for t in s) for w in range(-max(s), max(s) + 1) if w != 0)

def Q(s, a):
    # s a list, a an index: sum over w != 0, tau = +-2 of prod_(t != a) C(s_t; w) * C(s_a - 4; w + tau)
    tot = 0
    for w in range(-30, 31):
        if w == 0: continue
        for tau in (2, -2):
            pr = C(s[a] - 4, w + tau)
            for t in range(5):
                if t != a: pr *= C(s[t], w)
            tot += pr
    return tot

def lists(m):
    out = []
    def rec(rem, k, mx, cur):
        if k == 0:
            if rem == 0: out.append(tuple(cur))
            return
        for x in range(min(mx, rem), 1, -2):
            if x % 2 == 0: rec(rem - x, k - 1, x, cur + [x])
    rec(m, 5, m, [])
    return out

L24 = lists(24); L22 = lists(22)
assert len(L24) == 13 and len(L22) == 10, (len(L24), len(L22))

# ---- numbers typed by me from the texts as they stand (U22 Statement 4; N24 Lemma N24 (b); U22's Setting for p)
U22 = {(6,4,4,4,4): 8206, (6,6,4,4,2): 7714, (8,4,4,4,2): 7682, (6,6,6,2,2): 7264, (8,6,4,2,2): 7234,
       (8,8,2,2,2): 6786, (10,4,4,2,2): 7522, (10,6,2,2,2): 7134, (12,4,2,2,2): 7242, (14,2,2,2,2): 7128}
P22TEXT = {(6,4,4,4,4): 7692, (6,6,4,4,2): 7200, (8,4,4,4,2): 7168, (6,6,6,2,2): 6750, (8,6,4,2,2): 6720,
           (8,8,2,2,2): 6272, (10,4,4,2,2): 6720, (10,6,2,2,2): 6300, (12,4,2,2,2): 6336, (14,2,2,2,2): 6006}
U22PARTS = {(10,4,4,2,2): (6720, 288, 514), (10,6,2,2,2): (6300, 320, 514), (12,4,2,2,2): (6336, 384, 8, 514),
            (14,2,2,2,2): (6006, 544, 64, 514)}
N24 = {(6,6,4,4,4): (28872, 0, 30928), (8,4,4,4,4): (28728, 0, 30784), (10,4,4,4,2): (26880, 864, 29800),
       (6,6,6,4,2): (27000, 0, 29056), (8,6,4,4,2): (26880, 0, 28936), (12,4,4,2,2): (25344, 1152, 28552),
       (10,6,4,2,2): (25200, 960, 28216), (14,4,2,2,2): (24024, 1536, 27616), (16,2,2,2,2): (22880, 2048, 26984),
       (8,6,6,2,2): (25200, 0, 27256), (8,8,4,2,2): (25088, 0, 27144), (12,6,2,2,2): (23760, 1280, 27096),
       (10,8,2,2,2): (23520, 1120, 26696)}
N24WITHOUT = {(12,4,4,2,2): 28584, (14,4,2,2,2): 27904, (16,2,2,2,2): 27368, (12,6,2,2,2): 27126}
NOTHEAVY22 = 5174; H24 = 17440; ALL22 = 8206
Z7 = 32872; Z7B = 32346
ZMAP = {'Z1': 32428, 'Z2': 31892, 'Z3': 32178}
ZB = {'Z1': 32328, 'Z2': 31778, 'Z3': 31792}      # the numbers that the text Z20b claims (as returned)

diff = []
def chk(what, mine, theirs):
    if mine != theirs:
        diff.append((what, mine, theirs)); print('DIFFERS: %s: mine %s, text %s' % (what, mine, theirs))

print('== p(s) for the ten heavy lists of twenty-two, U22 number, rho')
SIX = [s for s in L22 if max(s) < 10]
assert len(SIX) == 6
for s in L22:
    p = pfive(s); chk('p%s' % (s,), p, P22TEXT[s])
    if s in SIX: chk('U22 six lists p+514 %s' % (s,), p + 514, U22[s])
    else: chk('U22 parts %s' % (s,), sum(U22PARTS[s]), U22[s]); chk('U22 parts p %s' % (s,), U22PARTS[s][0], p)
    print(s, 'p', p, 'U', U22[s], 'rho', U22[s] - p)
print('== N24 (b): five equal sums of twenty-four, + T+ + 2056')
for s in L24:
    p = pfive(s); chk('p24%s' % (s,), p, N24[s][0]); chk('N24 sum %s' % (s,), p + N24[s][1] + 2056, N24[s][2])
    print(s, 'five equal sums', p, 'T+', N24[s][1], 'N24', N24[s][2])
assert sorted(N24) == sorted(L24)

def sa(s, a):
    t = list(s); t[a] -= 2; return tuple(sorted(t, reverse=True))

# ---- my own table of Statement 4
print('== Statement 4: Q(s, a)')
MYQ = {}
for s in L24:
    for size in sorted(set(s), reverse=True):
        if size < 4: continue
        a = s.index(size); q = Q(s, a); A = sa(s, a); p = pfive(A); rho = U22[A] - p
        bound = U22[A] if size == 4 else q + rho
        if size == 4: assert q == p, (s, q, p)
        MYQ[(s, size)] = (q, A, p, U22[A], rho, bound)
        print(s, size, q, A, p, U22[A], rho, bound)
assert len(MYQ) == 27, len(MYQ)

# ---- my own long table of Statement 5
def placements(s):
    rows = []
    for size in sorted(set(s), reverse=True):
        if size >= 6: rows.append(('pi2', size, MYQ[(s, size)][5]))
    if 4 in s: rows.append(('pi1', 4, MYQ[(s, 4)][5]))
    rows.append(('pi3', None, 514)); rows.append(('pi4', None, NOTHEAVY22))
    return rows

def table(zn, verbose=True):
    """zn: the numbers for Z1, Z2, Z3.  Returns rows (list, placement, size, S, N, maybe, t7, t1, tz, closes, spare)."""
    zall = max(zn['Z1'], Z7B)          # given Z1 and Theorem 7's second sentence: for every C
    rows = []
    for s in L24:
        n = N24[s][2]
        for (pl, size, S) in placements(s):
            base = TT + S + n
            maybe = (REC - base) // 4
            t7 = base + 4 * Z7; t1 = base + 4 * zall; tz = None
            if pl == 'pi1' and s == (8,4,4,4,4): tz = base + 4 * min(zn['Z2'], zall)
            if pl == 'pi1' and s == (10,4,4,4,2): tz = base + 4 * min(zn['Z3'], zall)
            if t7 <= REC: closes, fin = 'T7', t1
            elif t1 <= REC: closes, fin = 'Z1', t1
            elif tz is not None and tz <= REC: closes, fin = ('Z2' if s == (8,4,4,4,4) else 'Z3'), tz
            else: closes, fin = 'open', (tz if tz is not None else t1)
            rows.append((s, pl, size, S, n, maybe, t7, t1, tz, closes, REC - fin, fin))
    return rows

ROWS = table(ZMAP)
assert len(ROWS) == 53, len(ROWS)

# ---- parse the text's tables
txt = open(TEXT, encoding='utf-8').read().split('\n')
def tup(x):
    m = re.search(r'\(([0-9,]+)\)', x); return tuple(int(v) for v in m.group(1).split(','))
st4 = []; st5short = []; st5long = []
for line in txt:
    if not line.startswith('| ('): continue
    cells = [c.strip() for c in line.strip().strip('|').split('|')]
    if len(cells) == 8 and re.fullmatch(r'\d+', cells[1]): st4.append(cells)
    elif len(cells) == 5 and ('Theorem 7' not in cells[0]) and re.search(r'\*\*\d+\*\*', cells[2]): st5short.append(cells)
    elif len(cells) == 11 and cells[2].startswith('(π'): st5long.append(cells)
print('parsed rows of the text: Statement 4: %d; Statement 5 short: %d; long: %d' % (len(st4), len(st5short), len(st5long)))
assert len(st4) == 27 and len(st5short) == 13 and len(st5long) == 53

print('== Statement 4 against the text')
seen = set()
for c in st4:
    s = tup(c[0]); size = int(c[1]); mine = MYQ[(s, size)]; seen.add((s, size))
    chk('Q %s %d' % (s, size), mine[0], int(c[2])); chk('s^(a) %s %d' % (s, size), mine[1], tup(c[3]))
    chk('p(s^(a)) %s %d' % (s, size), mine[2], int(c[4])); chk('U %s %d' % (s, size), mine[3], int(c[5]))
    chk('rho %s %d' % (s, size), mine[4], int(c[6])); chk('bound %s %d' % (s, size), mine[5], int(re.match(r'\d+', c[7]).group(0)))
assert seen == set(MYQ)
print('rows compared: %d' % len(st4))

print('== Statement 5, the long table, against the text')
PLN = {'(π1)': 'pi1', '(π2)': 'pi2', '(π3)': 'pi3', '(π4)': 'pi4'}
mine = {}
for r in ROWS: mine[(r[0], r[1], r[2] if r[1] == 'pi2' else None)] = r
seen = set()
for c in st5long:
    s = tup(c[0]); pl = PLN[c[2][:4]]; size = None
    if pl == 'pi2': size = int(re.search(r'class of (\d+)', c[2]).group(1))
    r = mine[(s, pl, size)]; seen.add((s, pl, size)); w = '%s %s %s' % (s, pl, size)
    chk('N24 ' + w, r[4], int(c[1])); chk('S ' + w, r[3], int(c[3])); chk('may be ' + w, r[5], int(c[5]))
    chk('total 32872 ' + w, r[6], int(c[6])); chk('total 32428 ' + w, r[7], int(c[7]))
    chk('total Z2/Z3 ' + w, r[8], None if c[8] == '-' else int(c[8]))
    cl = {'Theorem 7': 'T7', 'Z1 with Theorem 7': 'Z1', 'Z2': 'Z2', 'Z3': 'Z3'}.get(c[9], c[9])
    if s == (6,6,4,4,4) and pl == 'pi1':
        print('   case (alpha): text says %r; mine: closes %s, total with 32428 %d, with 31848: %d' % (c[9], r[9], r[7], TT + r[3] + r[4] + 4 * 31848))
    else:
        chk('closes by ' + w, r[9], cl); chk('to spare ' + w, r[10], int(c[10]))
    if pl == 'pi2':
        m = re.search(r'SP \(II\): (\d+) \+ (\d+)', c[4]); q = MYQ[(s, size)]
        chk('by-column Q ' + w, q[0], int(m.group(1))); chk('by-column rho ' + w, q[4], int(m.group(2)))
    if pl == 'pi1':
        chk('by-column list ' + w, MYQ[(s, 4)][1], tup(c[4]))
assert seen == set(mine)
print('rows compared: %d' % len(st5long))

print('== Statement 5, the short table, against the text')
for c in st5short:
    s = tup(c[0]); rs = [r for r in ROWS if r[0] == s and not (s == (6,6,4,4,4) and r[1] == 'pi1')]
    big7 = max(r[6] for r in rs); fin = max(r[11] for r in rs)
    t = c[1]
    if t.startswith('-'): chk('short: by T7 alone (open) %s' % (s,), big7, int(re.search(r'\((\d+)\)', t).group(1))); assert big7 > REC
    else: chk('short: by T7 alone %s' % (s,), big7, int(t)); assert big7 <= REC
    chk('short: given %s' % (s,), fin, int(re.search(r'\*\*(\d+)\*\*', c[2]).group(1)))
    top = [r for r in rs if r[11] == fin]
    chk('short: placement with the largest total %s' % (s,), sorted(set(PLN[c[3][:4]] for _ in [0])), sorted(set(r[1] for r in top)))
    need = set()
    for r in rs:
        if r[9] in ('Z1', 'Z2', 'Z3'): need.add(r[9])
    if 'Z2' in need or 'Z3' in need: need.add('Z1') if any(r[9] == 'Z1' for r in rs) else None
    said = set(re.findall(r'Z[123]', c[4]))
    chk('short: given what %s' % (s,), sorted(need), sorted(said))
    print(s, 'T7 alone: largest total', big7, '; given all:', fin, [ (r[1], r[2]) for r in top], 'needs', sorted(need))

print('== counts of placements (the twelve lists other than (6,6,4,4,4))')
tw = [r for r in ROWS if r[0] != (6,6,4,4,4)]
print('placements of the twelve lists: %d' % len(tw))
for k in ('T7', 'Z1', 'Z2', 'Z3', 'open'):
    rs = [r for r in tw if r[9] == k]
    print('  closes by %s: %d placements, of %d lists' % (k, len(rs), len(set(r[0] for r in rs))))
    if k == 'T7': print('     thinnest at 32872:', min((REC - r[6], r[0], r[1], r[2]) for r in rs))
    if k != 'T7':
        for r in rs: print('     ', r[0], r[1], r[2], 'may be', r[5], 'to spare', r[10])
print('  lists closed by T7 alone: %d' % sum(1 for s in L24 if s != (6,6,4,4,4) and all(r[9] == 'T7' for r in tw if r[0] == s)))
print('  lists closed given Z1 (no Z2, Z3): %d' % sum(1 for s in L24 if s != (6,6,4,4,4) and all(r[9] in ('T7', 'Z1') for r in tw if r[0] == s) and any(r[9] == 'Z1' for r in tw if r[0] == s)))
s6 = [r for r in ROWS if r[0] == (6,6,4,4,4)]
for r in s6: print('  (6,6,4,4,4)', r[1], r[2], 'S', r[3], 'may be', r[5], 't7', r[6], 't1', r[7], 'closes', r[9], 'spare', r[10])

print('== Statement 6 and 7')
print('not heavy: %d (text 493054); below 501954 by %d (text 8900)' % (TT + 4 * Z7 + ALL22 + H24, REC - (TT + 4 * Z7 + ALL22 + H24)))
b8 = TT + 7682 + 30784; b10 = TT + 7522 + 29800
print('374386? %d; 373242? %d; with Z2 %d, with Z3 %d; with 31848 for Z2: %d (text 501778)' % (b8, b10, b8 + 4 * 31892, b10 + 4 * 32178, b8 + 4 * 31848))
print('Statement 8 (i): 288, 320, 392, 608 on top of 514: %s' % [U22[s] - pfive(s) - 514 for s in [(10,4,4,2,2), (10,6,2,2,2), (12,4,2,2,2), (14,2,2,2,2)]])

print('== standing: the four N24 numbers without Propositions T24, P24; 7688 for 7128')
for s in L24:
    if s == (6,6,4,4,4): continue
    n = N24WITHOUT.get(s, N24[s][2])
    for (pl, size, S) in placements(s):
        # with 7688 for (14,2,2,2,2): pi1 of (14,4,2,2,2) has U = 7688; pi2 of (16,2,2,2,2) has rho = 1682
        S2 = S
        if s == (14,4,2,2,2) and pl == 'pi1': S2 = 7688
        if s == (16,2,2,2,2) and pl == 'pi2': S2 = 2838 + 7688 - 6006
        zz = max(ZMAP['Z1'], Z7B)
        if pl == 'pi1' and s == (8,4,4,4,4): zz = ZMAP['Z2']
        if pl == 'pi1' and s == (10,4,4,4,2): zz = ZMAP['Z3']
        tot = TT + S2 + n + 4 * zz
        if n != N24[s][2] or S2 != S: print('  ', s, pl, size, 'N', n, 'S', S2, 'total', tot, 'closes' if tot <= REC else 'DOES NOT CLOSE', 'with 32872:', TT + S2 + n + 4 * Z7)
        assert tot <= REC

print('== the joining: with the numbers that Z20b claims (Z1 %(Z1)d, Z2 %(Z2)d, Z3 %(Z3)d)' % ZB)
RB = table(ZB)
for r in RB:
    if r[0] == (6,6,4,4,4) and r[1] == 'pi1': continue
    if r[9] != 'T7' : print('  ', r[0], r[1], r[2], 'closes by', r[9], 'total', r[11], 'to spare', r[10])
tw = [r for r in RB if not (r[0] == (6,6,4,4,4))]
print('  largest total over the twelve lists: ', max((r[11], r[0], r[1], r[2]) for r in tw))
for s in L24:
    rs = [r for r in RB if r[0] == s and not (s == (6,6,4,4,4) and r[1] == 'pi1')]
    print('  ', s, 'largest total', max((r[11], r[1], r[2]) for r in rs))
print('  the two placements with nothing to spare: (8,4,4,4,4) pi1: %d; (10,4,4,4,2) pi1: %d' % (b8 + 4 * ZB['Z2'], b10 + 4 * ZB['Z3']))
print('  every C given Z1 at %d and Theorem 7 second sentence: %d' % (ZB['Z1'], max(ZB['Z1'], Z7B)))
print('DIFFERENCES IN ALL: %d' % len(diff))
