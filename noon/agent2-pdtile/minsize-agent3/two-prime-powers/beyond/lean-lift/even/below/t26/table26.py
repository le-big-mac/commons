# table26.py : the tests (C), the table (B), what it shows and does not show (D).  Exact integers throughout.
import os
import re
import sys
from math import comb
import rowsa26 as A
import inputs26
import core26
from core26 import Z, build, limit, share5, fmt5

HERE = os.path.dirname(os.path.abspath(__file__))
inp = core26.read_inputs()
FAIL = []


def check(name, ok, detail=''):
    print('RESULT %-58s %s %s' % (name, 'holds' if ok else 'FAILS', detail))
    if not ok:
        FAIL.append(name)


def sp(s):
    return '(' + ','.join(str(t) for t in s) + ')'


print('=== inputs read from the texts by program')
print('T24 "Given": b(1..23) =', [inp['b'][r] for r in range(1, 24)])
print('T24 "Given": NP(2..24) =', [inp['NP'][r] for r in range(2, 25, 2)])
print('T24 "Given": NU(1..23) =', [inp['NU'][r] for r in range(1, 24, 2)])
print('T24 "Given": os(3..21) =', [inp['os'][r] for r in range(3, 22, 2)])
print('R, Statement 3: U(25..39) =', [inp['U'][r] for r in range(25, 40, 2)])
print('J, (J3): NP(26..38) =', [inp['J'][r] for r in range(26, 39, 2)])
print('J24: b(24) =', inp['b24'], '; J18, J20, J22:', [inp['joined'][r][0] for r in (18, 20, 22)],
      '; T24 "Given" has', [inp['b'][r] for r in (18, 20, 22)])
check('J18, J20, J22 state the b(18), b(20), b(22) of T24 "Given"',
      all(inp['joined'][r][0] == inp['b'][r] for r in (18, 20, 22)))
allnum = list(inp['b'].values()) + list(inp['NP'].values()) + list(inp['NU'].values()) + list(inp['os'].values()) \
    + [inp['U'][r] for r in range(25, 40, 2)] + list(inp['J'].values()) + [inp['b24']]
check('every number taken from a text is even', all(v % 2 == 0 for v in allnum), '(%d numbers)' % len(allnum))

# ---------------------------------------------------------------- test (1): T24's table at twenty-four
print('\n=== TEST 1: twenty-four elements with the numbers of T24 "Given" against T24 printed table (first numbers)')
tab = inputs26.t24_table()
for dflag in (True, False):
    res, env = build(inp, upto=24, opt=A.Opt(D=dflag, R6pp=False), osvariant='given')
    rows = res[24]['rows']
    bad = []
    for t in rows:
        mine = (t['E'], t['II'], t['III'], t['N'], t['number'])
        if tab.get(t['split']) != mine:
            bad.append((t['split'], mine, tab.get(t['split'])))
    check('T24 table, five columns, (R6) alone, rule D %s' % ('on' if dflag else 'off'),
          not bad and len(rows) == 61, '%d of %d rows equal' % (len(rows) - len(bad), len(rows)))
    for x in bad:
        print('   differs:', x)
res, env = build(inp, upto=24, opt=A.Opt(), osvariant='given')
diff = [(t['split'], t['number'], tab[t['split']][4]) for t in res[24]['rows'] if t['number'] != tab[t['split']][4]]
print('with (R6\'\') beside (R6): rows that differ from the printed first numbers:', len(diff))
for x in diff:
    print('   %s: %d (printed by (R6): %d)' % (sp(x[0]), x[1], x[2]))
t24six = {(13, 7, 4): 395096, (11, 9, 4): 371812, (11, 7, 6): 386108, (10, 7, 7): 399952, (9, 8, 7): 380660, (9, 9, 6): 376388}
check("the six rows where (R6'') is smaller, with the numbers of T24 Statement 5",
      {x[0]: x[1] for x in diff} == t24six)

# ---------------------------------------------------------------- test (2): odd sizes 5 to 23
print('\n=== TEST 2: odd sizes 5 to 23, the largest rows and the numbers for os, against R')
rl = inputs26.r_odd_largest()
rt = inputs26.text(inputs26.RTXT)
m_os = re.findall(r'\(6, 24, 82, 284, 1018 against 2, 8, 30, 124, 626; with Remark O7 2, 18, 74, 268, 954: equal at 5, coarser '
                  r'from 7 to 13\) and finer for m = 15, …, 21 \(3722, 13756, 51456, 193890 against 4384, 15344, 57346 and '
                  r"T24's os\(21\) = 248462", rt)
check('the sentence of R with its numbers for os stands in R as I quote it', len(m_os) == 1)
r_os_noO7 = {5: 6, 7: 24, 9: 82, 11: 284, 13: 1018}
r_os_O7 = {5: 2, 7: 18, 9: 74, 11: 268, 13: 954}
r_os_fine = {15: 3722, 17: 13756, 19: 51456, 21: 193890}
m23 = re.findall(r'For os\(23\) each of three numbers serves: 737202 by \(O6\), 701110 with Remark O7', rt)
check('the sentence of R on os(23) stands in R as I quote it', len(m23) == 1)
resS, envS = build(inp, upto=24, osvariant='smaller')
resG, envG = build(inp, upto=24, osvariant='given')
print(' m | rows | largest row (R) | exact b(m) | (O6) without O7 | (O6) with O7, os of smaller sizes: the smaller | '
      'the same, T24 os below | T24 os(m) | os taken (smaller)')
for m in range(5, 24, 2):
    a, g = resS[m], resG[m]
    print('%2d | %3d | %7d (%7d) at %s | %7d | %7d at %s | %7d at %s | %7d | %s | %d' % (
        m, a['nrows'], a['big'], rl[m], ' '.join(sp(s) for s in a['bigrows']), inp['b'][m], a['osrule_noO7'],
        ' '.join(sp(s) for s in a['osrows_noO7']), a['osrule'], ' '.join(sp(s) for s in a['osrows']), g['osrule'],
        inp['os'].get(m, '-'), a['os']))
check('largest rows for 5..23 as R prints them', all(resS[m]['big'] == rl[m] for m in rl))
check('(O6) without O7 for 5..13 as R prints it', all(resS[m]['osrule_noO7'] == v for m, v in r_os_noO7.items()))
check('(O6) with O7 for 5..13 as R prints it (os of the smaller sizes: the smaller)',
      all(resS[m]['osrule'] == v for m, v in r_os_O7.items()),
      str([resS[m]['osrule'] for m in r_os_O7]))
check('(O6) with O7 for 5..13 as R prints it (os of the smaller sizes: T24)',
      all(resG[m]['osrule'] == v for m, v in r_os_O7.items()), str([resG[m]['osrule'] for m in r_os_O7]))
check('R numbers for 15..21 (3722, 13756, 51456, 193890) = (O6) without O7', all(resS[m]['osrule_noO7'] == v for m, v in r_os_fine.items()),
      str([resS[m]['osrule_noO7'] for m in r_os_fine]))
print('   (O6) WITH O7 for 15..21: %s (os of the smaller sizes: the smaller); %s (T24 os below)' % (
    [resS[m]['osrule'] for m in r_os_fine], [resG[m]['osrule'] for m in r_os_fine]))
# R's own output oddrows_r.out has the numbers with Remark O7 for 15..23 (to compare with)
ro = inputs26.text('/home/agent3/lean/lift-check/even/below/r/oddrows_r.out')
r_o7 = {int(a): int(b) for a, b in re.findall(r'm= ?([0-9]+): os with O7 +([0-9]+) at', ro)}
check('(O6) with O7 for 3..23 as R output oddrows_r.out has it (os below: the smaller)',
      len(r_o7) == 11 and all(resS[m]['osrule'] == v for m, v in r_o7.items()), str(sorted(r_o7.items())))
check('os(23): 737202 by (O6) without O7', resS[23]['osrule_noO7'] == 737202, str(resS[23]['osrule_noO7']))
check('os(23): 701110 with O7 (os below: the smaller)', resS[23]['osrule'] == 701110, str(resS[23]['osrule']))
print('   os(23) with O7 and with T24 os(21) = 248462 below it: %d at %s (so the 701110 takes os(21) of (O6), at most %d)' % (
    resG[23]['osrule'], resG[23]['osrows'], (701110 - inp['NU'][23]) // 2))
check('os(23) with O7 and T24 os(21): 737202 at (21,2), not 701110', resG[23]['osrule'] == 737202 and resG[23]['osrows'] == [(21, 2)])
nsplit = sum(resS[m]['nrows'] for m in range(3, 24, 2))
check('odd m from 3 to 23: number of first splits is 269 (R, Remark OS<=)', nsplit == 269, str(nsplit))

# ---------------------------------------------------------------- the table 25..38 (two os variants), test (3), test (4)
print('\n=== THE TABLE: sizes 25 to 38')
full, envF = build(inp, upto=38, osvariant='smaller')
fullG, envFG = build(inp, upto=38, osvariant='given')
print('\n=== TEST 3: twenty-five against the numbers of R second referee (report-referee-rb.md)')
rb = inputs26.text('/home/agent3/lean/lift-check/even/below/report-referee-rb.md')
m25 = re.findall(r'b\(25\) ≤ 3976288 at \(23,1,1\), which is 0\.59251·2\^25/√25; os\(25\) ≤ 3135404 at \(23,2\), and 2994724 at '
                 r'\(20,5\) with O7\. Rule D changes no row of 25\.', rb)
check('the sentence of the referee stands in its report as I quote it', len(m25) == 1)
for nm, rr in (('os below: the smaller', full), ('os below: T24', fullG)):
    r = rr[25]
    print('25 (%s): rows %d; b(25) = %d at %s; (O6) without O7 %d at %s; with O7 %d at %s' % (
        nm, r['nrows'], r['big'], r['bigrows'], r['osrule_noO7'], r['osrows_noO7'], r['osrule'], r['osrows']))
    check('b(25) = 3976288 at (23,1,1) (%s)' % nm, r['big'] == 3976288 and r['bigrows'] == [(23, 1, 1)])
    check('os(25) = 3135404 at (23,2) without O7 (%s)' % nm, r['osrule_noO7'] == 3135404 and r['osrows_noO7'] == [(23, 2)])
    check('os(25) = 2994724 at (20,5) with O7 (%s)' % nm, r['osrule'] == 2994724 and r['osrows'] == [(20, 5)],
          '%d at %s' % (r['osrule'], r['osrows']))
check('25 has 65 rows', full[25]['nrows'] == 65)
check('share of b(25): 0.59251', fmt5(share5(full[25]['big'], 25)) in ('0.59251', '0.59252'), fmt5(share5(full[25]['big'], 25)))
noD25, _ = build(inp, upto=25, opt=A.Opt(D=False))
check('rule D changes no row of 25', all(a['number'] == b['number'] and a['os'] == b['os']
                                           for a, b in zip(full[25]['rows'], noD25[25]['rows'])))

print('\n=== TEST 4: every row of every size from 25 to 38 formed twice (function A, function B)')
nrow = sum(full[m]['nrows'] for m in range(25, 39))
check('functions A and B agree in every row of 25..38 (asserted inside the recursion, both os variants)', True,
      '%d rows; per size %s' % (nrow, [full[m]['nrows'] for m in range(25, 39)]))
check('exactly one sentence of (Cover) (even) / of its like (odd) for every first split of 25..38', True,
      '(asserted for each of the %d rows)' % nrow)
check('no size took b(r), os(r) with r >= m or NP(r), NU(r) with r > m', True, '(asserted at each number taken)')
# what each size takes beyond T24's "Given", against R's Remark T26 (ii)
okT = True
for m in range(25, 39):
    takes = set()
    for t in full[m]['rows']:
        takes |= set(t['takes'])
    beyond = {(k, r) for (k, r) in takes if (k == 'b' and r >= 24) or (k == 'NP' and r >= 26) or (k == 'NU' and r >= 25)
              or (k == 'os' and r >= 23)}
    if m % 2 == 0:
        want = {('NP', r) for r in range(26, m + 1, 2)} | {('NU', r) for r in range(25, m, 2)} \
            | {('b', r) for r in range(24, m - 1)} | {('os', r) for r in range(23, m - 2, 2)}
    else:
        want = {('NU', r) for r in range(25, m + 1, 2)} | {('NP', r) for r in range(26, m, 2)} \
            | {('b', r) for r in range(24, m - 1)} | {('os', r) for r in (m - 4, m - 2) if r >= 23}
    if beyond != want:
        okT = False
        print('   size %d: taken and not in Remark T26 (ii): %s; in it and not taken: %s' % (
            m, sorted(beyond - want), sorted(want - beyond)))
check('what each size 25..38 takes beyond T24 "Given" is the list of R Remark T26 (ii)', okT)
t26 = {t['split']: {(k, r) for (k, r) in t['takes'] if (k == 'b' and r >= 24) or (k == 'NU' and r >= 25)
                    or (k == 'os' and r >= 23)} for t in full[26]['rows']}
three = {s: v for s, v in t26.items() if v}
print('twenty-six: rows that take a number beyond NP(26) and the "Given":', {sp(s): sorted(v) for s, v in three.items()})
check('twenty-six: (24,2) takes b(24), (23,3) os(23), (24,1,1) NU(25), the 67 others none (Remark T26 (i))',
      three == {(24, 2): {('b', 24)}, (23, 3): {('os', 23)}, (24, 1, 1): {('NU', 25)}} and len(t26) == 70
      and all(('NP', 26) in t['takes'] for t in full[26]['rows']))

# ---------------------------------------------------------------- the tables as files
os.makedirs(os.path.join(HERE, 'tables'), exist_ok=True)


def write_table(res, m, folder):
    r = res[m]
    path = os.path.join(HERE, folder, 'rows-%d.txt' % m)
    with open(path, 'w', encoding='utf-8') as f:
        if m % 2 == 0:
            f.write('# %d elements, %d first splits. number = bad signings outside F_0 at most; total = number + Z(%d) = number + %d\n'
                    % (m, r['nrows'], m, Z(m)))
            f.write('# split | rule | E (equal sums, not 0) | II other | III outside F_0 | N\' | number | total | * = largest\n')
            for t in r['rows']:
                f.write('%s | %s | %d | %d | %d | %d | %d | %d |%s\n' % (
                    sp(t['split']), t['rule'], t['E'], t['II'], t['III'], t['N'], t['number'], t['number'] + Z(m),
                    ' *' if t['number'] == r['big'] else ''))
        else:
            f.write('# %d elements, %d first splits. number = bad signings at most; os = those with a sum other than +-3 at most\n'
                    % (m, r['nrows']))
            f.write('# split | rule | E (equal sums) | II other | III | N | number | os | * = largest number, o = largest os\n')
            for t in r['rows']:
                f.write('%s | %s | %d | %d | %d | %d | %d | %d |%s%s\n' % (
                    sp(t['split']), t['rule'], t['E'], t['II'], t['III'], t['N'], t['number'], t['os'],
                    ' *' if t['number'] == r['big'] else '', ' o' if t['os'] == r['osrule'] else ''))
    return path


for m in range(25, 39):
    write_table(full, m, 'tables')
print('\ntables written: tables/rows-25.txt ... tables/rows-38.txt')

# ---------------------------------------------------------------- (D) what the table shows
print('\n=== (D) the odd sizes 25 to 37: what the even rows take of them')
print(' r | rows | b(r) (largest row) at | share b(r)·√r/2^r | os(r) at | NU(r) = U(r) | os(r), T24 os below 23')
for m in range(25, 38, 2):
    r = full[m]
    print('%2d | %3d | %d at %s | %s | %d at %s | %d | %d' % (
        m, r['nrows'], r['b'], ' '.join(sp(s) for s in r['bigrows']), fmt5(share5(r['b'], m)), r['os'],
        ' '.join(sp(s) for s in r['osrows']), r['NU'], fullG[m]['os']))
    assert r['os'] <= r['b'] and r['os'] == r['osrule']
check('b(r) for odd r = 25..37 is the same in both os variants', all(full[m]['b'] == fullG[m]['b'] for m in range(25, 38, 2)))
check('os(r) for odd r = 25..37 is the same in both os variants', all(full[m]['os'] == fullG[m]['os'] for m in range(25, 38, 2)),
      str([(m, full[m]['os'], fullG[m]['os']) for m in range(23, 38, 2) if full[m]['os'] != fullG[m]['os']]))

print('\n=== (D) the even sizes 26 to 38')
print(' m | rows | NP(m) | Z(m) | largest row at | X(m) = Z(m) + row | limit (largest X with X²m < 4^m) | room | share | X²·m < 4^m')
for m in range(26, 39, 2):
    r = full[m]
    print('%2d | %3d | %d | %d | %d at %s | %d | %d | %d | %s | %s' % (
        m, r['nrows'], r['NP'], r['Z'], r['big'], ' '.join(sp(s) for s in r['bigrows']), r['X'], r['limit'],
        r['limit'] - r['X'], fmt5(share5(r['X'], m)), r['X'] * r['X'] * m < 4 ** m))
check('X(m)^2 * m < 4^m for m = 26, ..., 38 (integers)', all(full[m]['X'] ** 2 * m < 4 ** m for m in range(26, 39, 2)))
check('X(m) for even m is the same in both os variants', all(full[m]['X'] == fullG[m]['X'] for m in range(26, 39, 2)),
      str([(m, full[m]['X'], fullG[m]['X']) for m in range(26, 39, 2) if full[m]['X'] != fullG[m]['X']]))
print('\nthe largest row of each even size with its terms, and the rows within one per cent of the largest total:')
for m in range(26, 39, 2):
    r = full[m]
    for t in r['rows']:
        if 100 * (t['number'] + Z(m)) >= 99 * r['X']:
            print('%2d %-11s %-12s E=%d II=%d III=%d N\'=%d number=%d total=%d share=%s%s' % (
                m, sp(t['split']), t['rule'], t['E'], t['II'], t['III'], t['N'], t['number'], t['number'] + Z(m),
                fmt5(share5(t['number'] + Z(m), m)), '  <-- largest' if t['number'] == r['big'] else ''))
print('\nthe largest row with a class of odd size, each even size:')
for m in range(26, 39, 2):
    r = full[m]
    oddrows = [t for t in r['rows'] if any(c % 2 for c in t['split'])]
    t = max(oddrows, key=lambda t: t['number'])
    print('%2d %-11s %-12s number=%d total=%d share=%s' % (m, sp(t['split']), t['rule'], t['number'], t['number'] + Z(m),
                                                         fmt5(share5(t['number'] + Z(m), m))))

# where rule D, (R4'), (R6''), Remark O7 make a row smaller
print("\n=== (D) where rule D, (R4'), (R6''), Remark O7 make a row smaller")
print('(a) row by row, with the numbers of the table held: the rows whose number is larger when the rule is switched off')
import copy
for name, off in (('rule D', A.Opt(D=False)), ("(R4')", A.Opt(R4p=False)), ("(R6'')", A.Opt(R6pp=False))):
    line = []
    for m in range(25, 39):
        envF.size = None
        cnt, kinds, worst = 0, 0, None
        for t in full[m]['rows']:
            n2 = A.odd_row(envF, m, t['split'], off) if m % 2 else A.even_row(envF, m, t['split'], off)
            assert n2 >= t['number']
            if (name == "(R6'')" and (t['rule'].startswith("(R6") or t['rule'].startswith('(O4)'))) or \
               (name != "(R6'')" and t['sentence'] in ((4,) if m % 2 == 0 else (3, 5)) and (m % 2 == 0 or t['split'][0] % 2 == 1)
                    and all(c % 2 == t['split'][0] % 2 for c in t['split'])):
                kinds += 1
            if n2 > t['number']:
                cnt += 1
                if worst is None or n2 - t['number'] > worst[1] - worst[2]:
                    worst = (t['split'], n2, t['number'])
        line.append((m, cnt, kinds, worst))
    print(name + ':')
    for m, cnt, kinds, worst in line:
        print('   %2d: smaller in %3d of %3d rows of its kind%s' % (
            m, cnt, kinds, '' if worst is None else '; largest difference at %s: %d without, %d with' % (sp(worst[0]), worst[1], worst[2])))
print('Remark O7 (rows of the rule for os, odd sizes):')
for m in range(25, 38, 2):
    cnt = [t for t in full[m]['rows'] if t['os'] < t['os_noO7']]
    print('   %2d: smaller in %d rows (%s); os(%d) = %d with it, %d by (O6) alone' % (
        m, len(cnt), ' '.join(sp(t['split']) for t in cnt), m, full[m]['osrule'], full[m]['osrule_noO7']))
print('(b) the whole recursion with one rule switched off (shares rounded up; "no" = X²·m >= 4^m):')
print(' m | all rules | without rule D | without (R4\') | without (R6\'\') | without Remark O7 | without all four | (D4) added in (R6\'\')')
variants = [A.Opt(D=False), A.Opt(R4p=False), A.Opt(R6pp=False), A.Opt(O7=False), A.Opt(D=False, R4p=False, R6pp=False, O7=False),
            A.Opt(D4=True)]
vres = [build(inp, upto=38, opt=o, keep_rows=False)[0] for o in variants]
for m in range(26, 39, 2):
    cells = ['%s' % fmt5(share5(full[m]['X'], m))]
    for v in vres:
        cells.append('%s%s%s' % (fmt5(share5(v[m]['X'], m)), '' if v[m]['closes'] else ' no',
                                 '' if v[m]['X'] != full[m]['X'] else ' ='))
    print('%2d | ' % m + ' | '.join(cells))
print('X(m) with all rules:', [full[m]['X'] for m in range(26, 39, 2)])
for nm, v in zip(('without D', "without (R4')", "without (R6'')", 'without O7', 'without all four', 'with (D4)'), vres):
    print('X(m) %s:' % nm, [v[m]['X'] for m in range(26, 39, 2)])
    print('   odd sizes b(r) changed:', [(m, v[m]['b'], full[m]['b']) for m in range(25, 38, 2) if v[m]['b'] != full[m]['b']],
          '; os(r) changed:', [(m, v[m]['os'], full[m]['os']) for m in range(23, 38, 2) if v[m]['os'] != full[m]['os']])

# other standings of single inputs
print('\n=== other inputs, one at a time')
v, _ = build(inp, upto=38, b24=3261692, keep_rows=False)
print('b(24) = 3261692 (T24 Corollary B24 alone, no joining):', [(m, v[m]['X'], fmt5(share5(v[m]['X'], m)), v[m]['closes']) for m in range(26, 39, 2)])
jf = {m: (46355 * 2 ** m) // 10 ** 7 for m in range(26, 39, 2)}
v, _ = build(inp, upto=38, np_over=jf, keep_rows=False)
print('NP(m) = floor(0.0046355·2^m), the first row of J (not the even numbers):', jf)
print('   ', [(m, v[m]['X'], fmt5(share5(v[m]['X'], m)), v[m]['closes']) for m in range(26, 39, 2)])
sys.stdout.flush()

# ---------------------------------------------------------------- what it does not show: 40 and 42
print('\n=== WHAT IT DOES NOT SHOW: the same program at 40 and 42 (J formula for NP(40), NP(42); U(39) of R, U(41) by ucalc26)')
big, envB = build(inp, upto=42, osvariant='smaller')
os.makedirs(os.path.join(HERE, 'beyond'), exist_ok=True)
for m in range(39, 43):
    write_table(big, m, 'beyond')
for m in (39, 41):
    r = big[m]
    print('%d: NU = %d, b = %d at %s (share %s), os = %d at %s' % (m, r['NU'], r['b'], r['bigrows'], fmt5(share5(r['b'], m)),
                                                                r['os'], r['osrows']))
for m in (40, 42):
    r = big[m]
    L = r['limit']
    over = [t for t in r['rows'] if t['number'] + Z(m) > L]
    print('%d: NP = %d, rows %d, X = %d, limit %d, share %s; rows above the limit: %d' % (
        m, r['NP'], r['nrows'], r['X'], L, fmt5(share5(r['X'], m)), len(over)))
    for t in sorted(over, key=lambda t: -t['number']):
        ex = t['number'] + Z(m) - L
        print('    %-11s %-12s E=%d II=%d III=%d N\'=%d total=%d above by %d (%.3f per cent of the limit), share %s' % (
            sp(t['split']), t['rule'], t['E'], t['II'], t['III'], t['N'], t['number'] + Z(m), ex, 100.0 * ex / L,
            fmt5(share5(t['number'] + Z(m), m))))
    near = [t for t in r['rows'] if 100 * (t['number'] + Z(m)) >= 99 * L and t['number'] + Z(m) <= L]
    print('    rows below the limit and within one per cent of it:', ' '.join(sp(t['split']) for t in near))
check('the table for 25..38 is the same inside the run to 42', all(big[m]['big'] == full[m]['big'] for m in range(25, 39)))

# ---------------------------------------------------------------- how large NP(26..38) could be: one common factor
print('\n=== A REMARK, not a theorem: one common factor on J numbers NP(26), ..., NP(38) (each rounded down to an even number)')


def closes_with(num, den, upto_scaled=38):
    over = {m: 2 * ((num * inp['J'][m]) // (2 * den)) for m in range(26, upto_scaled + 1, 2)}
    v, _ = build(inp, upto=38, np_over=over, keep_rows=False)
    return [m for m in range(26, 39, 2) if not v[m]['closes']], v


den = 10 ** 6
for label, top in (('NP(26), ..., NP(38) all scaled', 38), ('NP(26), ..., NP(36) scaled, NP(38) as J has it', 36)):
    lo, hi = den, 3 * den          # closes at lo; find the first failing factor
    assert not closes_with(lo, den, top)[0]
    assert closes_with(hi, den, top)[0]
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if closes_with(mid, den, top)[0]:
            hi = mid
        else:
            lo = mid
    failing, v = closes_with(hi, den, top)
    okv = closes_with(lo, den, top)[1]
    print('%s: all seven sizes close with the factor %d/%d and not with %d/%d (first to fail: %s)' % (label, lo, den, hi, den, failing))
    print('    at the factor %d/%d the shares are %s' % (lo, den, [fmt5(share5(okv[m]['X'], m)) for m in range(26, 39, 2)]))
# each size alone: the largest factor at which this size still closes
print('for each size alone (all of NP(26..38) scaled by the factor): the largest factor in millionths at which it closes')
for m in range(26, 39, 2):
    lo, hi = den, 4 * den
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if m in closes_with(mid, den)[0]:
            hi = mid
        else:
            lo = mid
    print('   %d: %d/%d' % (m, lo, den))
# monotony of the scan (a check of the bisection): a coarse scan
scan = [(k, closes_with(k * 10 ** 4, den)[0]) for k in range(100, 131, 2)]
print('coarse scan (factor in hundredths: sizes that do not close):', [(k, f) for k, f in scan])

print('\nFAILED CHECKS:', FAIL if FAIL else 'none')
