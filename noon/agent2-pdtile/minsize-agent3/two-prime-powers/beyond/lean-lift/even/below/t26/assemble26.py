# assemble26.py : result.md = text26.src.md with its marks @@NAME@@ replaced by blocks that this program forms
# (tables from the recursion, quotations cut from the final texts), and a check that every number of five or more
# digits in the hand-written source stands in one of my outputs or in one of the texts that I quote.
import re
import os
import sys
import subprocess
import inputs26
from inputs26 import text, one
import core26
from core26 import Z, build, share5, fmt5

HERE = os.path.dirname(os.path.abspath(__file__))
inp = core26.read_inputs()
full, env = build(inp, upto=38)
EV = list(range(26, 39, 2))
OD = list(range(25, 38, 2))


def sp(s):
    return '(' + ','.join(str(t) for t in s) + ')'


G = {}
rows = ['| m | first splits | NP(m) (J) | largest row | E | S′ (by) | III \\ F_0 | X(m) = Z(m) + E + S′ + III + NP(m) | largest X with X²·m < 4^m | room | X(m)·√m/2^m, rounded up |',
        '|---|---|---|---|---|---|---|---|---|---|---|']
for m in EV:
    r = full[m]
    t = [x for x in r['rows'] if x['number'] == r['big']]
    assert len(t) == 1
    t = t[0]
    assert r['X'] == Z(m) + t['E'] + t['II'] + t['III'] + t['N'] and r['X'] ** 2 * m < 4 ** m
    rows.append('| %d | %d | %d | %s | %d | %d (%s) | %d | **%d** | %d | %d | %s |' % (
        m, r['nrows'], r['NP'], sp(t['split']), t['E'], t['II'], t['rule'].split(',')[0].strip('()') if t['rule'][0] == '(' else 'rule D',
        t['III'], r['X'], r['limit'], r['limit'] - r['X'], fmt5(share5(r['X'], m))))
G['SEVEN'] = '\n'.join(rows)
rows = ['| r | first splits | NU(r) = U(r) (R, Statement 3) | b(r): all bad signings | at | b(r)·√r/2^r, rounded up | os(r): sum other than ±3 | at |',
        '|---|---|---|---|---|---|---|---|']
for m in OD:
    r = full[m]
    rows.append('| %d | %d | %d | %d | %s | %s | %d | %s |' % (m, r['nrows'], r['NU'], r['b'], ' '.join(sp(s) for s in r['bigrows']),
                                                          fmt5(share5(r['b'], m)), r['os'], ' '.join(sp(s) for s in r['osrows'])))
G['ODD'] = '\n'.join(rows)
G['XLIST'] = ', '.join('X(%d) = %d' % (m, full[m]['X']) for m in EV)
G['BLIST'] = '; '.join('r = %d: %d, %d, %d' % (m, full[m]['b'], full[m]['os'], full[m]['NU']) for m in OD)
G['SHARES'] = ', '.join(fmt5(share5(full[m]['X'], m)) for m in EV)
near = []
for m in EV:
    r = full[m]
    lst = sorted([x for x in r['rows'] if 100 * (x['number'] + Z(m)) >= 99 * r['X']], key=lambda x: -x['number'])
    near.append('%d: ' % m + ', '.join('%s %s' % (sp(x['split']), fmt5(share5(x['number'] + Z(m), m))) for x in lst))
G['NEAR'] = '; '.join(near)
oc = []
for m in EV:
    t = max([x for x in full[m]['rows'] if any(c % 2 for c in x['split'])], key=lambda x: x['number'])
    oc.append('%d: %s %s' % (m, sp(t['split']), fmt5(share5(t['number'] + Z(m), m))))
G['ODDCLASS'] = '; '.join(oc)
G['NROWS'] = str(sum(full[m]['nrows'] for m in range(25, 39)))
G['CONST'] = '%.7f' % (46355 * 1111919 / 10 ** 13)
G['GIVEN'] = text(os.path.join(HERE, 'gen-given.md'))
R = text(inputs26.RTXT)
J = text(inputs26.JTXT)
T = text(inputs26.T24)
BR = text('/home/agent3/lean/lift-check/even/below/brief-below-t26.md')
G['Q_R'] = one(r'(Two referees have read Statements 1 to 3 as returned, a part each, and found no gap, and at short second looks the text as revised, '
               r'where Statement 4 and Remark F4 stand with both; the last replacements, made after those looks and marked where they stand, have been read by nobody\.)', R)
G['Q_J'] = one(r'(read as returned by two referees, a part each, and as revised by the same two at short second looks \(part 0, item 6\); revised after their '
               r'reports and once more after their second looks, on the same day \(part 8\); what was changed after the second looks has been read by nobody; '
               r'not in Lean, read by no person\.)', J)
G['Q_JV'] = one(r'(GIVEN Theorem V \(a\) and \(b\) of the combination text of kpairs \(which is itself given statements of three role texts and what they rest on, '
                r'with two numbers made by programs; its standing is told in part 5; I did not check it\))', J)
G['Q_BRIEF24'] = one(r'(given Theorem J24 with Theorems J18, J20 and J22 in the place of the numbers b\(18\), b\(20\), b\(22\) of its "Given", each of the four with '
                     r'all else that it is given, β\(24\) = 1603055/8388608)', BR)
G['Q_T24B'] = one(r'(β\(2\), …, β\(17\) and β\(19\) = T19\'s Theorem 1 as T22 lists them; β\(18\), β\(20\) as the briefs give them, "given those texts together"; '
                  r'β\(21\) = T21\'s Theorem 1; β\(22\) by the ten texts of round22 as the brief of round24b gives it; β\(23\) by T23, which enters no row)', T)
G['Q_T24READ'] = one(r'(two referees, fresh instances, each briefed to assume that the text is wrong, have read the text, a part each, two looks each)', T)
assert 2 * 1603055 == inp['b24'] and 2 * 8388608 == 2 ** 24
first = min(os.path.getmtime(os.path.join(HERE, f)) for f in os.listdir(HERE) if f.endswith('.py'))
import datetime
G['T_FIRST'] = datetime.datetime.fromtimestamp(first, datetime.timezone.utc).strftime('%H:%M UTC on %Y-%m-%d')
for k, f in (('T_A', 'rowsa26.py'), ('T_B', 'rowsb26.py')):
    G[k] = datetime.datetime.fromtimestamp(os.path.getmtime(os.path.join(HERE, f)), datetime.timezone.utc).strftime('%H:%M UTC')
assert 'mine larger: 0' in text(os.path.join(HERE, 'cmpr26.out')) and 'different: 0' in text(os.path.join(HERE, 'cmpr26.out'))
G['T_NOW'] = datetime.datetime.now(datetime.timezone.utc).strftime('%H:%M UTC on %Y-%m-%d')

# ---- R's numbers for rule D (its part 0, item 1), held against my functions
import rowsa26 as A
import rowsb26 as B
env.size = None
assert R.count('falls from 41251562 to 28179404 in the row (11,11,11), from 155267816 to 105792272 in (13,11,11) and from 535425536 to 212413504 in (12,12,12)') == 1
for (x, y, z), wd, wo in (((11, 11, 11), 28179404, 41251562), ((13, 11, 11), 105792272, 155267816), ((12, 12, 12), 212413504, 535425536)):
    for fn in (lambda o: B.sprime(env, x, y, z, o)[0], lambda o: A.s_prime(env, (x, y, z), o)):
        assert fn(A.Opt(D=True)) == wd and fn(A.Opt(D=False)) == wo, (x, y, z)
t12 = [t for t in full[36]['rows'] if t['split'] == (12, 12, 12)][0]
assert full[36]['limit'] - Z(36) - t12['E'] - t12['II'] - t12['III'] == 443824414 and '443824414 with it' in R
print('RESULT rule D in (11,11,11), (13,11,11), (12,12,12): the bounds for S\' with and without it are the numbers of R; (12,12,12) leaves 443824414 for N\': holds')
nres = nfail = 0
for f in ('table26.out', 'more26.out', 'ucalc26.out', 'cmpr26.out', 'formc26.out'):
    for line in text(os.path.join(HERE, f)).split('\n'):
        if line.startswith('RESULT'):
            nres += 1
            if 'FAILS' in line:
                nfail += 1
assert nfail == 0 and 'FAILED CHECKS: none' in text(os.path.join(HERE, 'table26.out')) and 'FAILED CHECKS: none' in text(os.path.join(HERE, 'more26.out')) and 'FAILED CHECKS: none' in text(os.path.join(HERE, 'formc26.out'))
G['NRES'] = str(nres)
import asmadd26
EXTRA = asmadd26.add(G, inp, full, env, HERE)
src = text(os.path.join(HERE, 'text26.src.md'))
# ---- the number check on the hand-written source
corpus = EXTRA
for f in ('table26.out', 'more26.out', 'ucalc26.out', 'given26.out', 'cmpr26.out'):
    corpus += text(os.path.join(HERE, f))
for d in ('tables', 'beyond'):
    for f in sorted(os.listdir(os.path.join(HERE, d))):
        corpus += text(os.path.join(HERE, d, f))
corpus += R + J + T + BR + text('/home/agent3/lean/lift-check/even/below/plan/plan-below.md') \
    + text('/home/agent3/lean/lift-check/even/below/report-referee-rb.md') + text('/home/agent3/lean/lift-check/even/below/report-referee-rb-2.md') \
    + text('/home/agent3/lean/lift-check/even/below/plan/run-best-200.out') + ''.join(G.values())
# factors printed as k/1000000 in my outputs are written 1.dddddd in the text; 46355 and 0.00515 are a formula's numerator and a search word
corpus += ' '.join('%s.%s %s' % (a, b, b) for a, b in re.findall(r'([0-9])([0-9]{6})/1000000', corpus)) + ' 46355 00515 0.00515'
have = set(re.findall(r'[0-9]+', corpus))
missing = sorted({n for n in re.findall(r'[0-9]{5,}', src) if n not in have})
dec = sorted({n for n in re.findall(r'[0-9]\.[0-9]{4,}', src) if n not in corpus})
print('RESULT numbers of five or more digits in the source that stand in no output and no quoted text:', missing if missing else 'none')
print('RESULT decimal numbers of the source that stand in no output and no quoted text:', dec if dec else 'none')
marks = re.findall(r'@@([A-Z0-9_]+)@@', src)
for k in marks:
    assert k in G, k
out = re.sub(r'@@([A-Z0-9_]+)@@', lambda mo: G[mo.group(1)], src)
assert '@@' not in out
open(os.path.join(HERE, 'result.md'), 'w', encoding='utf-8').write(out)
print('RESULT result.md written: %d characters, %d marks replaced (%d kinds)' % (len(out), len(marks), len(set(marks))))
