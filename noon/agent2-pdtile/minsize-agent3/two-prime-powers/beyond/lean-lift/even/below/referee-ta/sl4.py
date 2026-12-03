# Referee ta, second look, run 4: the five NU raised alone in (I); Remark B, Remark O, Remark 23, the counts of part 5; the five inequalities.
import sys, re
sys.path.insert(0, '/home/agent3/lean/lift-check/even/below/referee-ta')
import rtab
from rtab import *
from rtab2 import run_I, Ucache

EV = list(range(26, 39, 2))
S0, R0 = run_I(18, 38)
X0 = [R0[m]['X'] for m in EV]
b, NP, NUo, os_ = read_t24_given()


def raised(name, r, base, top):
    out = []
    for idx in (0, 1):
        def t(v):
            S, R = run_I(18, 38, over={(name, r): v})
            return ([R[m]['X'] for m in EV] == X0, all(closes(R[m]['X'], m) for m in EV))[idx]
        lo, hi = base, top
        assert t(lo)
        if t(hi):
            out.append('>=%d' % hi)
            continue
        while hi - lo > 2:
            mid = (lo + hi) // 4 * 2
            if t(mid):
                lo = mid
            else:
                hi = mid
        out.append(lo)
    return out
print('raised alone in (I), steps of two: [last value with no X(m) changed, last value with all seven closing]')
for r in (15, 17, 19, 21, 23):
    print('   NU(%d) = %d:' % (r, NUo[r]), raised('NU', r, NUo[r], 40 * NUo[r] + 100))

# ---- Remark B: the rows of twenty-two and twenty-four with O(18) = 9278, O(20) = 35538, b(22) = 851172
def table_at(m, bover):
    S = Store()
    S.b = dict(b); S.NP = dict(NP); S.NUo = dict(NUo); S.os = dict(os_)
    S.b.update(bover)
    return {sp: even_row(S, sp, {'R6pp': False}) for sp in parts(m)}
t22a = table_at(22, {})
t22b = table_at(22, {18: 57898, 20: 220294})
mv = [(sp, t22a[sp]['num'], t22b[sp]['num']) for sp in t22a if t22a[sp]['num'] != t22b[sp]['num']]
print('twenty-two, rows that move by the Rules with b(18) = 57898, b(20) = 220294:', mv)
print('   851172 - Z(22) =', 851172 - Z(22), '; largest row by the Rules at 22 (first numbers):', max((q['num'], sp) for sp, q in t22b.items()))
t24a = table_at(24, {})
t24b = table_at(24, {18: 57898, 20: 220294, 22: 851172})
mv = [(sp, t24a[sp]['num'], t24b[sp]['num']) for sp in t24a if t24a[sp]['num'] != t24b[sp]['num']]
print('twenty-four, rows that move by the Rules with the three numbers:', len(mv), mv)
tab = read_t24_table()
# last numbers of T24's column "row"
last = {}
for line in open(rtab.T24, encoding='utf-8'):
    if line.startswith('| (') and line.count('|') == 9:
        cells = [c.strip() for c in line.strip().strip('|').split('|')]
        if len(cells) == 8 and re.fullmatch(r'[\d; †]+', cells[5]) and re.fullmatch(r'\d+', cells[6]):
            sp = tuple(int(t) for t in re.findall(r'\d+', cells[0]))
            if sum(sp) == 24 and sp not in last:
                last[sp] = int(re.findall(r'\d+', cells[5])[-1])
print("T24's column row, last numbers: rows", len(last), '; largest', max((v, sp) for sp, v in last.items()), '; second', sorted(((v, sp) for sp, v in last.items()), reverse=True)[1])
print('   all six moved rows below 557536:', all(x[2] < 557536 for x in mv), '; 3261692 - Z(24) =', 3261692 - Z(24))
# rows of T24's table whose printed cell is a lemma's number and which take b(18), b(20), b(22) by the Rules
two = [t[0] for t in tab if t[2]]
print('   rows with a second number in a cell:', two, '; of them moved by the Rules:', [x[0] for x in mv if x[0] in two])

# ---- Remark O
print('os(23): 240278 + 8*57604 =', NUo[23] + 8 * 57604, '; with 57898:', NUo[23] + 8 * 57898, '; in (I): 240278 + 8*59092 =', NUo[23] + 8 * 59092, '; (21,2) with 215998:', NUo[23] + 2 * 215998,
      '; b(5) =', b[5], '; (701110 - 240278)/2 =', (701110 - NUo[23]) // 2)
# os(23) in (II) with b(18) = 57898 by my program
Sx, Rx = rtab.run('smaller', {}, 38, Uvals={m: Ucache(m) for m in range(25, 42, 2)}, over={('b', 18): 57898})
print('   (II) with b(18) = 57898: os(23) =', Sx.os[23])
# the five inequalities
Sb = rtab.base_store('smaller')
print('os(s) <= b(s), s = 15..23 in (II):', [(s, Sb.os[s], b[s], Sb.os[s] <= b[s]) for s in range(15, 24, 2)])

# ---- Remark 23: rows taking b(23), os(21) in (II)
S2, R2 = rtab.run('smaller', {}, 38, Uvals={m: Ucache(m) for m in range(25, 42, 2)}, keep=True)
cnt23 = cnt21 = 0
first21 = []
big23 = []
for m in range(25, 39):
    f = even_row if m % 2 == 0 else odd_row
    for sp in parts(m):
        S2.taken = set(); S2.limit = None
        q = f(S2, sp, {})
        if ('b', 23) in S2.taken:
            cnt23 += 1
            if m % 2 == 0 and q['num'] == R2[m]['big']:
                big23.append((m, sp))
            if m % 2 and (q['num'] == R2[m]['b'] or q['osn'] == R2[m]['os']):
                big23.append((m, sp))
        if ('os', 21) in S2.taken:
            cnt21 += 1
            if m <= 26:
                first21.append((m, sp))
print('(II): rows of 25..38 taking b(23):', cnt23, '; of them a largest row or a largest os row:', big23)
print('(II): rows of 25..38 taking os(21):', cnt21, '; those of 25 and 26:', first21)

# ---- part 5: (R4') and (R6'') counts in (II)
def rows_with(S, m, opt):
    S.limit = None
    f = even_row if m % 2 == 0 else odd_row
    return [f(S, sp, opt) for sp in parts(m)]
for m in (25, 38):
    a = rows_with(S2, m, {}); c = rows_with(S2, m, {'R4p': False})
    kind = [x for x in a if x['kind'] in ('R4', 'O3')]
    print("(R4') makes the row's number smaller at", m, ':', sum(1 for x, y in zip(a, c) if x['num'] < y['num']), 'of', len(kind), 'rows of three classes of one parity without a class of one element')
for m in (25, 26, 38):
    a = rows_with(S2, m, {}); c = rows_with(S2, m, {'R6pp': False})
    kind = [x for x in a if x['kind'] in ('R6', 'O4')]
    print('(R6") smaller than (R6) at', m, ':', sum(1 for x, y in zip(a, c) if x['num'] < y['num']), 'of', len(kind), 'rows of its kind without a class of one element')
