# Referee's own evaluation of the Rules (R1)-(R6), (R4') for twenty-two elements, from the TEXT of the Rules.
import re, sys
from math import comb
TEXT = sys.argv[1]
def Z(r): return comb(r, r//2) if r % 2 == 0 else 0
def M(r): return comb(r, r//2)
b = dict(zip(range(1, 21), [0, 2, 2, 6, 8, 22, 28, 78, 96, 292, 344, 1078, 1260, 4046, 4654, 15218, 17394, 57604, 65526, 219190]))
O = {r: b[r] - Z(r) for r in b}
NP = dict(zip(range(2, 22, 2), [0, 0, 0, 0, 2, 8, 34, 136, 544, 2178]))
NUodd = dict(zip(range(1, 22, 2), [0, 0, 2, 8, 26, 92, 330, 1202, 4448, 16668, 62838]))
def NU(r): return NUodd[r] if r % 2 else Z(r) + NP[r]
os_ = {3: 0, 5: 2, 7: 8, 9: 30, 11: 124, 13: 626, 15: 4384, 17: 17394, 19: 65526}
def PP(a, c):
    v = O[a]*O[c]*2 - (O[a]-os_[a])*(O[c]-os_[c])
    assert v % 2 == 0
    return v//2
def R2(cl):
    p = 1; q = 1
    for r in cl: p *= Z(r) + O[r]; q *= Z(r)
    return p - q
def Ecount(x, y, z):
    t = 0
    for s in range(-22, 23):
        if s == 0: continue
        if (x+s) % 2 or (y+s) % 2 or (z+s) % 2: continue
        if abs(s) > min(x, y, z): continue
        t += comb(x, (x+s)//2)*comb(y, (y+s)//2)*comb(z, (z+s)//2)
    return t
def half(v):
    assert v % 2 == 0, v
    return v//2
def R4(x, y, z, prime=True):
    sz = [x, y, z]
    t = []; u = []
    for i in range(3):
        a = sz[i]; o1 = sz[(i+1) % 3]; o2 = sz[(i+2) % 3]
        ti = NP[a+o1]*NP[a+o2]/2
        ui = min(ti, NP[a+o1]*M(o2), NP[a+o2]*M(o1))
        t.append(ti); u.append(ui)
    r4 = min(sum(t), sum(u) + min(t))
    r4p = min(t[i] + u[(i+1) % 3] + u[(i+2) % 3] for i in range(3))
    return r4, r4p
def R5(a, c):
    return 2*(NU(a+1)/2)*(NU(c+1)/2)
def R6(x, y, z):
    best = None
    for (yy, zz) in ((y, z), (z, y)):
        v = NU(x+yy)*min(NU(x+zz)/2, M(zz) + NP[yy+zz]/2, 2**zz)
        best = v if best is None else min(best, v)
    return best, Z(x)*PP(y, z) + O[x]*O[y]*O[z]
LEM = {(19, 3): 114692, (17, 5): 100960, (15, 7): 97296, (14, 6, 2): 2*14616, (12, 8, 2): 2*13276, (10, 10, 2): 2*14184,
       (12, 6, 4): 6*3704, (10, 8, 4): 6*3504, (8, 8, 6): 752*22 + 70*70*2, (10, 6, 6): 928*22 + 252*20*2}
NPB = 8206; LIMIT = 836930 - comb(22, 11)
def row(sp):
    """returns dict: E, II (rules), II_r4only, III_rules, III (with lemma), rule"""
    d = dict(E=0, II=0, II4=0, III0=0, rule='')
    k = len(sp)
    if k == 1 or sp == (21, 1):
        d['rule'] = 'R1'
    elif k == 2:
        a, c = sp
        if a % 2 == 0: d['III0'] = R2(sp); d['rule'] = 'R1+R2'
        else: d['III0'] = PP(a, c); d['rule'] = 'R1+R3'
    else:
        odd = [r for r in sp if r % 2]
        if 1 in sp:
            rest = list(sp); rest.remove(1)
            d['II'] = d['II4'] = R5(rest[0], rest[1]); d['rule'] = 'R5'
        elif not odd:
            d['E'] = Ecount(*sp); r4, r4p = R4(*sp); d['II'] = min(r4, r4p); d['II4'] = r4; d['III0'] = R2(sp); d['rule'] = 'R4+R2'
        else:
            x = [r for r in sp if r % 2 == 0][0]
            ii, iii = R6(x, odd[0], odd[1]); d['II'] = d['II4'] = ii; d['III0'] = iii; d['rule'] = 'R6'
    d['III'] = LEM.get(sp, d['III0'])
    for key in ('E', 'II', 'II4', 'III0', 'III'):
        assert d[key] == int(d[key]); d[key] = int(d[key])
    d['row0'] = d['E'] + d['II'] + d['III0'] + NPB
    d['row'] = d['E'] + d['II'] + d['III'] + NPB
    d['row4'] = d['E'] + d['II4'] + d['III'] + NPB
    return d
parts = []
for a in range(22, 0, -1):
    if a == 22: parts.append((22,)); continue
for a in range(21, 10, -1): parts.append((a, 22-a))
for a in range(20, 0, -1):
    for c in range(min(a, 22-a-1), 0, -1):
        e = 22 - a - c
        if e >= 1 and e <= c: parts.append((a, c, e))
assert len(parts) == len(set(parts)) == 52, len(parts)
# parse the text's table
rows_text = {}
for line in open(TEXT, encoding='utf8'):
    m = re.match(r'^\| \(([0-9,]+)\) \| (.*)\|\s*$', line)
    if not m: continue
    sp = tuple(int(v) for v in m.group(1).split(','))
    cells = [c.strip() for c in m.group(2).split('|')]
    if len(cells) < 6 or len(sp) > 3 or sum(sp) != 22: continue
    if sp in rows_text: continue   # the first table only (Theorem A22)
    rows_text[sp] = cells
print('rows of the text table parsed:', len(rows_text))
assert set(rows_text) == set(parts), (set(parts) ^ set(rows_text))
def nums(c): return [int(v) for v in re.findall(r'\d+', c.replace('†', ''))]
ndiff = 0; closed = 0; opened = 0; closed0 = 0; bylemma = []; r4changes = []
for sp in parts:
    d = row(sp); c = rows_text[sp]
    E_t = nums(c[0]); II_t = nums(c[1]); III_t = nums(c[2]); NP_t = nums(c[3]); row_t = nums(c[4]); tot_t = nums(c[5]); last = c[6]
    exp_III = [d['III0'], d['III']] if d['III'] != d['III0'] else [d['III']]
    exp_row = [d['row0'], d['row']] if d['III'] != d['III0'] else [d['row']]
    diffs = []
    if E_t != [d['E']]: diffs.append(('E', E_t, d['E']))
    if II_t != [d['II']]: diffs.append(('II', II_t, d['II']))
    if III_t != exp_III: diffs.append(('III', III_t, exp_III))
    if NP_t != [NPB]: diffs.append(('NP', NP_t, NPB))
    if row_t != exp_row: diffs.append(('row', row_t, exp_row))
    if tot_t != [d['row'] + comb(22, 11)]: diffs.append(('tot', tot_t, d['row'] + comb(22, 11)))
    spare = LIMIT - d['row']
    word_closed = 'closed' in last; word_open = 'open' in last
    ln = nums(last.split('†')[0] if '†' in last else last)
    if spare >= 0:
        closed += 1
        if not word_closed or word_open or ln[:1] != [spare]: diffs.append(('last', last, spare))
    else:
        opened += 1
        if not word_open or word_closed or ln[:1] != [-spare]: diffs.append(('last', last, spare))
    if LIMIT - d['row0'] >= 0: closed0 += 1
    elif spare >= 0: bylemma.append(sp)
    if d['II'] != d['II4']: r4changes.append((sp, d['II4'], d['II'], d['row4'], LIMIT - d['row4']))
    if diffs: ndiff += 1; print('DIFF', sp, diffs)
    print(sp, d['rule'], 'E', d['E'], 'II', d['II'], 'III', exp_III, 'row', exp_row, 'spare', spare)
print('rows differing from the text:', ndiff)
print('closed', closed, 'open', opened, '; closed by the Rules alone', closed0, '; closing only by a lemma', bylemma)
print('rows where (R4prime) lowers (R4): (split, R4, R4prime, row with R4 only, spare with R4 only)', r4changes)
print('LIMIT', LIMIT, 'max row', max(row(sp)['row'] for sp in parts), 'upper end', max(row(sp)['row'] for sp in parts) + comb(22, 11))
odd_rows = [sp for sp in parts if any(r % 2 for r in sp)]
print('largest row with a class of odd size:', max((row(sp)['row'], sp) for sp in odd_rows), 'plus F0', max(row(sp)['row'] for sp in odd_rows) + comb(22, 11))
thin = sorted((LIMIT - row(sp)['row'], sp) for sp in parts if LIMIT - row(sp)['row'] >= 0)[:6]
print('thinnest closed rows:', thin)
# Remark B
def with_O(o18=None, o20=None):
    global O
    old = dict(O)
    if o18 is not None: O[18] = o18
    if o20 is not None: O[20] = o20
    r = {sp: row(sp)['row'] for sp in parts}
    O = old
    return r
base = {sp: row(sp)['row'] for sp in parts}
r18 = with_O(o18=9278); r20 = with_O(o20=35538)
print('rows changed by O(18)=9278:', {sp: (base[sp], r18[sp]) for sp in parts if base[sp] != r18[sp]})
print('rows changed by O(20)=35538:', {sp: (base[sp], r20[sp]) for sp in parts if base[sp] != r20[sp]})
print('largest O(20) keeping (20,2) closed:', (LIMIT - NPB)//2, ' largest O(18) keeping (18,4) closed', (LIMIT - NPB)//6)
