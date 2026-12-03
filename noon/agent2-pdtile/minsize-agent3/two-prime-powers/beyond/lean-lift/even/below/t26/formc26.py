# formc26.py : after the referees' reports.  The recursion started at eighteen (referee tb's "form C": b(r), os(r) for
# 18 <= r <= 24 by R's Statements 2 and 4, no value for eighteen to twenty-four elements given), by my own program;
# the starts at 12 and at 10; J's formula and R's U from eighteen on; the constant "in J's form" (referee ta);
# the referees' own unread findings, each formed again.
import re
import copy
import inputs26
import ucalc26
import core26
import rowsa26 as A
import rowsb26 as B
from core26 import Z, build, share5, fmt5, limit

inp = core26.read_inputs()
EV = list(range(26, 39, 2))
OD = list(range(25, 38, 2))
FAIL = []


def check(name, ok, detail=''):
    print('RESULT %-58s %s %s' % (name, 'holds' if ok else 'FAILS', detail))
    if not ok:
        FAIL.append(name)


def sp(s):
    return '(' + ','.join(str(t) for t in s) + ')'


II_, envII = build(inp, upto=38)                                   # the text as returned (form II)
C, envC = build(inp, upto=38, start=18, osvariant='given13')      # form C: the table forms 18..38 itself
C2, envC2 = build(inp, upto=38, start=18, osvariant='smaller')
C3, envC3 = build(inp, upto=38, start=18, osvariant='rule')

print('=== FORM C by my program: the recursion started at eighteen')
print('b(18), ..., b(24) by the rules:', [envC.bd[r] for r in range(18, 25)])
for r in range(18, 25):
    x = C[r]
    print('   %d: NP or NU of the "Given" %d; largest row %d at %s; b(%d) = %d (exact value in T24 "Given" or J24: %d)%s' % (
        r, x['NU'] if r % 2 else x['NP'], x['big'], ' '.join(sp(s) for s in x['bigrows']), r, envC.bd[r], envII.bd[r],
        '' if r % 2 == 0 else '; os(%d) = %d at %s' % (r, x['os'], ' '.join(sp(s) for s in x['osrows']))))
check('b(18..24) are the seven numbers of referee tb', [envC.bd[r] for r in range(18, 25)] == [59092, 65832, 224768, 249772, 861204, 953916, 3297596])
print('os(15), ..., os(23):', [envC.osd[r] for r in range(15, 24, 2)], '; form II:', [envII.osd[r] for r in range(15, 24, 2)])
print(' m | X(m) form C | X(m) form II | difference | limit | room | share (up) | largest row | closes')
for m in EV:
    x = C[m]
    print('%d | %d | %d | %d | %d | %d | %s | %s | %s' % (m, x['X'], II_[m]['X'], x['X'] - II_[m]['X'], x['limit'], x['limit'] - x['X'],
                                                    fmt5(share5(x['X'], m)), ' '.join(sp(s) for s in x['bigrows']), x['closes']))
check('form C: X(26..36) unchanged, X(38) = 44519516880, all seven close',
      all(C[m]['X'] == II_[m]['X'] for m in EV[:-1]) and C[38]['X'] == 44519516880 and all(C[m]['closes'] for m in EV))
check('form C: share at 38 is 0.99840 and the room 71567821', fmt5(share5(C[38]['X'], 38)) == '0.99840' and C[38]['limit'] - C[38]['X'] == 71567821)
print(' r | NU(r) | b(r) form C at | b(r) form II | os(r) form C at | os(r) form II')
for r in range(19, 38, 2):
    x = C[r]
    print('%d | %d | %d at %s | %d | %d at %s | %d' % (r, x['NU'], x['b'], ' '.join(sp(s) for s in x['bigrows']), envII.bd[r],
                                                     x['os'], ' '.join(sp(s) for s in x['osrows']), envII.osd[r]))
check('form C: b(r), r = 25..37, as in form II', all(C[r]['b'] == II_[r]['b'] for r in OD))
check('form C: os(25), os(27), os(29) = 3039348, 11554192, 44093906 (referee tb); os(31..37) as in form II',
      [C[r]['os'] for r in (25, 27, 29)] == [3039348, 11554192, 44093906] and all(C[r]['os'] == II_[r]['os'] for r in (31, 33, 35, 37)))
check('form C: the same numbers with the reading "the smaller for each size" of os below 18',
      all(C2[m].get('X') == C[m].get('X') and C2[m]['b'] == C[m]['b'] and C2[m].get('os') == C[m].get('os') for m in range(18, 39)))
same3 = all(C3[m].get('X') == C[m].get('X') and C3[m]['b'] == C[m]['b'] and C3[m].get('os') == C[m].get('os') for m in range(18, 39))
print('with os(3..17) by (O6) and Remark O7 as well (no os of T24 taken): every X(m), b(r), os(r) from 18 to 38 the same:', same3)
if not same3:
    print('   differences:', [(m, C3[m].get('X'), C[m].get('X'), C3[m]['b'], C[m]['b'], C3[m].get('os'), C[m].get('os')) for m in range(18, 39)
                              if (C3[m].get('X'), C3[m]['b'], C3[m].get('os')) != (C[m].get('X'), C[m]['b'], C[m].get('os'))])
print('   os(3..17) by the rule:', [envC3.osd[r] for r in range(3, 18, 2)], '; T24:', [inp['os'][r] for r in range(3, 18, 2)])
# which numbers of T24's "Given" form C takes
takes = set()
for m in list(range(15, 18, 2)) + list(range(18, 39)):
    for t in C[m]['rows']:
        takes |= set(t['takes'])
given = sorted((k, r) for (k, r) in takes if (k == 'b' and r <= 17) or (k == 'NP' and r <= 24) or (k == 'NU' and r <= 23) or (k == 'os' and r <= 13))
for k in ('b', 'NP', 'NU', 'os'):
    print('form C takes of T24 "Given": %s(r) for r in %s' % (k, [r for kk, r in given if kk == k]))
tab = sorted((k, r) for (k, r) in takes if (k == 'b' and 18 <= r <= 24) or (k == 'os' and 15 <= r <= 23))
print('form C takes of the table\'s own numbers below 25:', tab)
check('form C takes no b(r) of the "Given" above 17 and no os above 13',
      max(r for k, r in given if k == 'b') == 17 and max(r for k, r in given if k == 'os') == 13)
for m in range(18, 25):
    assert all(k not in ('b', 'os') or r < m for t in C[m]['rows'] for k, r in t['takes'])
nrowsC = sum(C[m]['nrows'] for m in range(18, 39))
print('rows of the sizes 18 to 38 in form C: %d (%s); rows of 15 and 17 formed for os: %d' % (
    nrowsC, [C[m]['nrows'] for m in range(18, 25)], C[15]['nrows'] + C[17]['nrows']))
# the three numbers "by the Rules alone" in the table texts
print('largest rows by the Rules at 20, 22, 24 outside F_0: %d at %s; %d at %s; %d at %s' % (
    C[20]['big'], C[20]['bigrows'], C[22]['big'], C[22]['bigrows'], C[24]['big'], C[24]['bigrows']))
check('224768 = 184756 + 40012, 861204 = 705432 + 155772, 3297596 = 2704156 + 593440',
      (Z(20), C[20]['big'], Z(22), C[22]['big'], Z(24), C[24]['big']) == (184756, 40012, 705432, 155772, 2704156, 593440))

print('\n=== the starts at 16, 14, 12 and 10 (a remark)')
for st in (16, 14, 12, 10, 8):
    v, e = build(inp, upto=38, start=st, osvariant='given13', keep_rows=False, check_exact=False)
    print('start %2d: shares %s; do not close: %s; b(%d..24) = %s' % (
        st, [fmt5(share5(v[m]['X'], m)) for m in EV], [m for m in EV if not v[m]['closes']], st, [e.bd[r] for r in range(st, 25)]))

print('\n=== J formula and R\'s U in the places of the lemma texts\' NP and NU from eighteen on (a remark), start 18')
jf = {r: inputs26.j_np_formula(r) for r in (18, 20, 22, 24)}
uu = {r: inp['U'][r] for r in (19, 21, 23)}
print('J formula at 18, 20, 22, 24:', jf, '; lemma texts:', {r: inp['NP'][r] for r in jf})
print('R U at 19, 21, 23:', uu, '; lemma texts:', {r: inp['NU'][r] for r in uu})
for nm, kw in (('both', dict(np_over=jf, nu_over=uu)), ('NU(19), NU(21), NU(23) only', dict(nu_over=uu)), ('NP(18..24) only', dict(np_over=jf)),
               ('NP(24) only', dict(np_over={24: jf[24]})), ('NP(22), NP(24) only', dict(np_over={22: jf[22], 24: jf[24]}))):
    kw2 = dict(kw)
    if 'np_over' in kw2:        # J's numbers for 26..38 must stay: np_over replaces only the sizes named
        pass
    v, e = build(inp, upto=38, start=18, osvariant='given13', keep_rows=False, check_exact=False, **kw2)
    print('%s: shares %s; do not close: %s' % (nm, [fmt5(share5(v[m]['X'], m)) for m in EV], [m for m in EV if not v[m]['closes']]))

for nm, rr in (('R U(r) for every odd r from 5 to 23', range(5, 24, 2)), ('R U(r) for r = 15, ..., 23', range(15, 24, 2)), ('R U(17), ..., U(23)', range(17, 24, 2))):
    v, e = build(inp, upto=38, start=18, osvariant='given13', keep_rows=False, check_exact=False, nu_over={r: inp['U'][r] for r in rr})
    print('%s in the place of NU(r): shares %s; do not close: %s; X(m) as in form C: %s' % (
        nm, [fmt5(share5(v[m]['X'], m)) for m in EV], [m for m in EV if not v[m]['closes']], all(v[m]['X'] == C[m]['X'] for m in EV)))
for r in (18, 20, 22, 24):
    v, e = build(inp, upto=38, start=18, osvariant='given13', keep_rows=False, check_exact=False, np_over={r: jf[r]})
    print('J formula for NP(%d) alone: shares %s; do not close: %s' % (r, [fmt5(share5(v[m]['X'], m)) for m in EV], [m for m in EV if not v[m]['closes']]))
print('\n=== form C: each lemma number at divisors prime to 3 for sixteen to twenty-four elements raised alone')
for kind, r in (('NP', 16), ('NP', 18), ('NP', 20), ('NP', 22), ('NP', 24), ('NU', 15), ('NU', 17), ('NU', 19), ('NU', 21), ('NU', 23)):
    base = inp[kind][r]

    def ok(val, which):
        inp3 = copy.deepcopy(inp)
        inp3[kind][r] = val
        v, _ = build(inp3, upto=38, start=18, osvariant='given13', keep_rows=False, check_exact=False)
        return all(v[m]['closes'] for m in EV) if which == 0 else all(v[m]['X'] == C[m]['X'] for m in EV)
    out = []
    for which in (0, 1):
        lo, hi = base, 2 ** r
        if ok(hi, which):
            out.append('the trivial 2^%d' % r)
            continue
        while hi - lo > 2:
            mid = (lo + hi) // 2
            mid -= mid % 2
            if mid == lo:
                mid += 2
            if ok(mid, which):
                lo = mid
            else:
                hi = mid
        out.append('%d' % lo)
    print('%s(%d) = %d: all seven close in form C while it is <= %s; no X(m) of form C changes while it is <= %s' % (kind, r, base, out[0], out[1]))

print('\n=== the constant "in J\'s form" (referee ta, change 1): NP(m) = 2*floor(c*2^(m-1)) for m = 26..38')


def with_c(k, den, **kw):
    over = {m: 2 * ((k * 2 ** (m - 1)) // den) for m in EV}
    v, _ = build(inp, upto=38, np_over=over, keep_rows=False, **kw)
    return v, over


for nm, kw in (('form II', dict()), ('form I', dict(start=18, osvariant='given13'))):
    for c7 in (51542, 51543):
        v, over = with_c(c7, 10 ** 7, **kw)
        print('%s, c = 0.00%d: NP(26) = %d; do not close: %s; X(36) - limit = %d' % (nm, c7, over[26], [m for m in EV if not v[m]['closes']],
                                                                               v[36]['X'] - v[36]['limit']))
    lo, hi = 4635500000, 6000000000          # in units of 10^-12
    assert not [m for m in EV if not with_c(lo, 10 ** 12, **kw)[0][m]['closes']]
    assert [m for m in EV if not with_c(hi, 10 ** 12, **kw)[0][m]['closes']]
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if [m for m in EV if not with_c(mid, 10 ** 12, **kw)[0][m]['closes']]:
            hi = mid
        else:
            lo = mid
    vf = with_c(hi, 10 ** 12, **kw)[0]
    print('%s: the largest c in units of 10^-12 at which all seven close: 0.%012d; at 0.%012d fail: %s' % (
        nm, lo, hi, [m for m in EV if not vf[m]['closes']]))
    # the common factor on J's rounded numbers, in millionths
    den = 10 ** 6

    def fails(num):
        over = {m: 2 * ((num * inp['J'][m]) // (2 * den)) for m in EV}
        v, _ = build(inp, upto=38, np_over=over, keep_rows=False, **kw)
        return [m for m in EV if not v[m]['closes']], over
    lo, hi = den, 3 * den
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if fails(mid)[0]:
            hi = mid
        else:
            lo = mid
    print('%s: common factor on J numbers: all seven close at %d/%d, and at %d/%d fail %s; NP(26) at the last closing factor: %d' % (
        nm, lo, den, hi, den, fails(hi)[0], fails(lo)[1][26]))
print('0.0046355 * 1.111919 =', '%.10f' % (46355 * 1111919 / 10 ** 13))

print('\n=== b(23) in this table (both referees): the rows that take it, form II')
rows23all = [(m, t['split']) for m in range(25, 39) for t in II_[m]['rows'] if ('b', 23) in t['takes']]
rows23 = [(m, s) for m, s in rows23all if 1 not in s]      # with a class of one element b(23) stands only in a product with b(1) = 0
print('rows in which my functions ask for b(23): %d; of these with a class of one element (the product is 0): %d: %s' % (
    len(rows23all), len(rows23all) - len(rows23), [(m, sp(s)) for m, s in rows23all if 1 in s]))
print('rows of 25..38 that take b(23): %d; the first: %s; by size: %s' % (
    len(rows23), [(m, sp(s)) for m, s in rows23[:4]], {m: sum(1 for mm, s in rows23 if mm == m) for m in range(25, 39)}))
big23 = [(m, s) for m, s in rows23 if s in II_[m]['bigrows'] or (m % 2 and s in II_[m]['osrows'])]
check('56 rows take b(23); none is a largest row or a largest os row', len(rows23) == 56 and not big23, str(big23))
inp23 = copy.deepcopy(inp)
inp23['b'][23] = 953916
v23, e23 = build(inp23, upto=38, keep_rows=False)
check('with the rule\'s 953916 for b(23) no number of (a) or (b) of form II changes',
      all(v23[m]['b'] == II_[m]['b'] for m in range(25, 39)) and all(v23[r]['os'] == II_[r]['os'] for r in OD))
rowsC23 = [(m, t['split']) for m in range(25, 39) for t in C[m]['rows'] if ('b', 23) in t['takes'] and 1 not in t['split']]
print('form C: the same %d rows take the table\'s own b(23) = %d; a largest row among them: %s' % (
    len(rowsC23), envC.bd[23], [(m, s) for m, s in rowsC23 if s in C[m]['bigrows'] or (m % 2 and s in C[m]['osrows'])]))
os21rows = [(m, sp(t['split'])) for m in range(25, 39) for t in II_[m]['rows'] if ('os', 21) in t['takes']]
print('rows of 25..38 that take os(21): %d, the first %s' % (len(os21rows), os21rows[:3]))

print('\n=== at odd sizes the (R5) number is never the smaller one (referee ta, its own)')
for nm, res, env in (('form II', II_, envII), ('form C', C, envC)):
    env.size = None
    n_odd = n_even = lt = eq_odd = eq_even = 0
    opt = A.Opt()
    for r in (list(range(19, 38, 2)) if nm == 'form C' else OD):
        for t in res[r]['rows']:
            s = t['split']
            if len(s) == 3 and s[2] == 1:
                a, c = s[0], s[1]
                five = A.r5(env, a, c)
                if a % 2:
                    other = A.equal_sums(s, 1) + A.s_prime(env, s, opt)
                    n_odd += 1
                    eq_odd += (five == other)
                else:
                    other = A.mixed_II(env, 1, a, c, opt)
                    n_even += 1
                    eq_even += (five == other)
                if five < other:
                    lt += 1
    print('%s: rows (a,c,1) with a, c odd: %d (the (R5) number equal to E + S\' in %d); with a, c even: %d (equal to the (O4) number in %d); '
          '(R5) smaller: %d' % (nm, n_odd, eq_odd, n_even, eq_even, lt))
    if nm == 'form II':
        check('form II, sizes 25..37: 54 + 51 = 105 rows with a class of one element; the (R5) number is the same number in all',
              (n_odd, n_even, lt) == (54, 51, 0) and eq_odd == 54 and eq_even == 51)

print('\n=== the counts "of its kind" again (referee ta, offered 4): rows of three classes of one parity, each at least two; rows of mixed parity without a class of one')
for name, off in (('rule D', A.Opt(D=False)), ("(R4')", A.Opt(R4p=False)), ("(R6'')", A.Opt(R6pp=False))):
    line = []
    for m in range(25, 39):
        envII.size = None
        cnt = kinds = 0
        for t in II_[m]['rows']:
            s = t['split']
            if len(s) != 3 or min(s) == 1:
                continue
            par = len({c % 2 for c in s})
            if (name == "(R6'')") != (par == 2):
                continue
            kinds += 1
            n2 = A.odd_row(envII, m, s, off) if m % 2 else A.even_row(envII, m, s, off)
            cnt += (n2 > t['number'])
        line.append('%d: %d of %d' % (m, cnt, kinds))
    print('%s makes the row\'s number smaller in: %s' % (name, '; '.join(line)))

print('\n=== referee tb, its own: the two comparisons and the row (20,2,2)')
tab = inputs26.t24_table()
s24 = inputs26.text(inputs26.T24)
start = s24.index('| 3-split | equal sums | II other | III | N′ | row | row + 2704156 | |')
end = s24.index('So **50 of the 61 first splits are closed')
last = {}
for ln in s24[start:end].split('\n'):
    if ln.startswith('| ('):
        cells = [c.strip() for c in ln.strip().strip('|').split('|')]
        last[tuple(int(t) for t in cells[0].strip('()').split(','))] = int(re.findall(r'[0-9]+', cells[5])[-1])
mx = max(last.values())
print('T24 table, the last number of each cell "row": largest %d at %s' % (mx, [s for s, v in last.items() if v == mx]))
inp4 = copy.deepcopy(inp)
inp4['b'][18], inp4['b'][20], inp4['b'][22] = Z(18) + 9278, Z(20) + 35538, 851172
r24, e24 = build(inp4, upto=24, opt=A.Opt(R6pp=False), osvariant='given', check_exact=False)
moved = [(t['split'], tab[t['split']][4], t['number']) for t in r24[24]['rows'] if t['number'] != tab[t['split']][4]]
print('twenty-four by the Rules with b(18) = 57898, b(20) = 220294, b(22) = 851172: rows that move (split, T24 first number, now):')
for x in moved:
    print('   %s: %d -> %d (T24 last number of the cell: %d)' % (sp(x[0]), x[1], x[2], last[x[0]]))
check('six rows move; (20,2,2) reads 525412; each moved row is below 557536, the row (10,8,6)',
      len(moved) == 6 and dict((x[0], x[2]) for x in moved)[(20, 2, 2)] == 525412 and all(x[2] < 557536 for x in moved) and mx == 557536
      and last[(10, 8, 6)] == 557536)
e22 = core26.Env()
e22.bd, e22.NPd, e22.NUd, e22.osd = dict(inp4['b']), dict(inp['NP']), dict(inp['NU']), dict(inp['os'])
vals = [B.even_terms(e22, 22, s, A.Opt(R6pp=False))['number'] for s in ((18, 2, 2), (18, 4), (20, 2))]
print('twenty-two by the Rules with O(18) = 9278, O(20) = 35538: (18,2,2), (18,4), (20,2) =', vals, '; (10,6,6) by the Rules:',
      B.even_terms(e22, 22, (10, 6, 6), A.Opt(R6pp=False))['number'])
check('137190, 63874, 79282, each below 145740', vals == [137190, 63874, 79282] and max(vals) < 145740)

print('\n=== os(23) (both referees, each its own)')
x = II_[23]
print('form II: os(23) = %d at %s = NU(23) + b(18)*b(5) = %d + %d*%d; (21,2): %d; (19,4): %d' % (
    x['osrule'], x['osrows'], inp['NU'][23], inp['b'][18], inp['b'][5], inp['NU'][23] + 2 * envII.osd[21], inp['NU'][23] + 6 * envII.osd[19]))
print('with b(18) = 57898: %d; with the rule\'s b(18) = 59092 (form C): os(23) = %d at %s' % (inp['NU'][23] + 8 * 57898, C[23]['os'], C[23]['osrows']))
print('with os(21) = 215998 (T24, Lemma L213) the row (21,2) reads %d' % (inp['NU'][23] + 2 * 215998))
check('701110 = 240278 + 8*57604 at (18,5); 703462 with 57898; 672274 for (21,2) with 215998',
      x['osrows'] == [(18, 5)] and inp['NU'][23] + 8 * inp['b'][18] == 701110 and inp['NU'][23] + 8 * 57898 == 703462 and inp['NU'][23] + 2 * 215998 == 672274)
print('the five pairs below 25 (form II): os(s) <= b(s):', [(s, envII.osd[s], envII.bd[s], envII.osd[s] <= envII.bd[s]) for s in range(15, 24, 2)])
check('os(s) <= b(s) for every odd s <= 23 in form II and for every odd s <= 37 in form C',
      all(envII.osd[s] <= envII.bd[s] for s in range(3, 24, 2)) and all(envC.osd[s] <= envC.bd[s] for s in range(3, 38, 2)))
check('all numbers of form C up to 38 are even', all(v % 2 == 0 for d in (envC.bd, envC.NPd, envC.NUd, envC.osd) for v in d.values()))

# the tables of form C as files
import os
HERE = os.path.dirname(os.path.abspath(__file__))
os.makedirs(os.path.join(HERE, 'tables-I'), exist_ok=True)
for m in range(18, 39):
    r = C[m]
    with open(os.path.join(HERE, 'tables-I', 'rows-%d.txt' % m), 'w', encoding='utf-8') as f:
        if m % 2 == 0:
            f.write('# form (I): %d elements, %d first splits. number = bad signings outside F_0 at most; total = number + %d\n' % (m, r['nrows'], Z(m)))
            f.write('# split | rule | E | II other | III outside F_0 | N\' | number | total | * = largest\n')
            for t in r['rows']:
                f.write('%s | %s | %d | %d | %d | %d | %d | %d |%s\n' % (sp(t['split']), t['rule'], t['E'], t['II'], t['III'], t['N'], t['number'],
                                                                   t['number'] + Z(m), ' *' if t['number'] == r['big'] else ''))
        else:
            f.write('# form (I): %d elements, %d first splits. number = bad signings at most; os = those with a sum other than +-3 at most\n' % (m, r['nrows']))
            f.write('# split | rule | E | II other | III | N | number | os | * = largest number, o = largest os\n')
            for t in r['rows']:
                f.write('%s | %s | %d | %d | %d | %d | %d | %d |%s%s\n' % (sp(t['split']), t['rule'], t['E'], t['II'], t['III'], t['N'], t['number'], t['os'],
                                                                     ' *' if t['number'] == r['big'] else '', ' o' if t['os'] == r['osrule'] else ''))
print('\ntables of form (I) written: tables-I/rows-18.txt ... rows-38.txt')
print('\nFAILED CHECKS:', FAIL if FAIL else 'none')
