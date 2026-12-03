# more26.py : beside table26.py: the plan's seven numbers and the reason for each difference; what the seven
# largest rows take; evenness of every number formed; other standings of b(24) and of the joined values.
import re
import copy
from math import isqrt
from fractions import Fraction
import rowsa26 as A
import inputs26
import ucalc26
import core26
from core26 import Z, build, share5, fmt5

inp = core26.read_inputs()
FAIL = []


def check(name, ok, detail=''):
    print('RESULT %-58s %s %s' % (name, 'holds' if ok else 'FAILS', detail))
    if not ok:
        FAIL.append(name)


def sp(s):
    return '(' + ','.join(str(t) for t in s) + ')'


def nearest5(X, m):
    """X sqrt(m)/2^m to five places, rounded to the nearest (half up), in integers"""
    N4 = (4 * X * X * m * 10 ** 10) // 4 ** m
    return (isqrt(N4) + 1) // 2


full, env = build(inp, upto=38)
EV = list(range(26, 39, 2))

print('=== evenness of every number of the table (so that every half of the Rules is whole)')
nums = [('b', r, v) for r, v in env.bd.items()] + [('NP', r, v) for r, v in env.NPd.items()] \
    + [('NU', r, v) for r, v in env.NUd.items()] + [('os', r, v) for r, v in env.osd.items()]
odd = [x for x in nums if x[2] % 2]
check('all numbers b(1..38), NP(2..38), NU(1..37), os(3..37) of the table are even', not odd, '%d numbers; odd: %s' % (len(nums), odd))
check('os(r) <= b(r) for every odd r', all(env.osd[r] <= env.bd[r] for r in env.osd))

print('\n=== what the seven largest rows take')
for m in EV:
    t = [x for x in full[m]['rows'] if x['number'] == full[m]['big']]
    assert len(t) == 1
    t = t[0]
    print('%d %s %s: takes %s' % (m, sp(t['split']), t['rule'], ', '.join(
        '%s(%d)=%d' % (k, r, {'b': env.bd, 'NP': env.NPd, 'NU': env.NUd, 'os': env.osd}[k][r]) for k, r in sorted(t['takes']))))

print('\n=== the plan: its seven numbers, mine, and the reason for each difference')
plan = inputs26.text('/home/agent3/lean/lift-check/even/below/plan/plan-below.md')
mm = re.findall(r'mine gives (0\.[0-9]{5}), (0\.[0-9]{5}), (0\.[0-9]{5}), (0\.[0-9]{5}), (0\.[0-9]{5}), (0\.[0-9]{5}), (0\.[0-9]{5})\]', plan)
assert len(mm) == 1
planshare = dict(zip(EV, mm[0]))
print('the plan (statement 7 of its map):', planshare)
print('mine, rounded up:                ', {m: fmt5(share5(full[m]['X'], m)) for m in EV})
print('mine, rounded to the nearest:    ', {m: fmt5(nearest5(full[m]['X'], m)) for m in EV})
check('my seven shares rounded to the nearest are the plan seven', all(fmt5(nearest5(full[m]['X'], m)) == planshare[m] for m in EV))
# the plan's inputs, as its program rulesrun9.py forms them (read, not copied): NP(m) = int(0.0046355*2^m) + 1;
# NU(odd m) = int(share*(1+1e-9)*2^m) + 1 with the share in floating point; os(21) = 215998; no Remark O7
npl = {m: (46355 * 2 ** m) // 10 ** 7 + 1 for m in EV}
assert all(npl[m] == int(float('0.0046355') * 2.0 ** m) + 1 for m in EV)
print('NP of the plan (floor + 1):', npl)
print('NP of J (even numbers):    ', {m: inp['J'][m] for m in EV}, '; differences', [npl[m] - inp['J'][m] for m in EV])
v1, _ = build(inp, upto=38, np_over=npl, keep_rows=False)
print('my program with the NP of the plan and all else mine: X(m) =', [v1[m]['X'] for m in EV])
print('   X(m) - mine:', [v1[m]['X'] - full[m]['X'] for m in EV], '; shares to the nearest', [fmt5(nearest5(v1[m]['X'], m)) for m in EV])
nul = {}
for m in range(25, 38, 2):
    f = ucalc26.U(m, frac=True) * Fraction(10 ** 9 + 1, 10 ** 9)
    nul[m] = f.numerator // f.denominator + 1
print('NU(odd) as the plan forms it (my exact sum times (1 + 1e-9), integer part, plus 1; its own sum is floating point):', nul)
print('   minus U(m):', [nul[m] - inp['U'][m] for m in range(25, 38, 2)])
inp2 = copy.deepcopy(inp)
inp2['os'][21] = 215998
v2, _ = build(inp2, upto=38, np_over=npl, nu_over=nul, opt=A.Opt(O7=False), osvariant='given', keep_rows=False)
print('my program with the plan inputs (NP, NU(odd), os(21) = 215998, T24 os below 21, no Remark O7):')
print('   X(m) =', [v2[m]['X'] for m in EV], '; X(m) - mine:', [v2[m]['X'] - full[m]['X'] for m in EV])
print('   shares to the nearest:', [fmt5(nearest5(v2[m]['X'], m)) for m in EV])
print('   b(odd): ', [(m, v2[m]['b'], v2[m]['b'] - full[m]['b']) for m in range(25, 38, 2)])
print('   os(odd):', [(m, v2[m]['os'], v2[m]['os'] - full[m]['os']) for m in range(23, 38, 2)])
check('with the plan inputs the shares to the nearest are the plan seven', all(fmt5(nearest5(v2[m]['X'], m)) == planshare[m] for m in EV))
check('X(m) with the plan inputs differs from mine by the NP alone', all(v2[m]['X'] == v1[m]['X'] for m in EV))
pl25 = re.findall(r'm=  25 \(odd\) bound\*sqrt\(m\)/2\^m = (0\.[0-9]+)', inputs26.text('/home/agent3/lean/lift-check/even/below/plan/run-best-200.out'))
pl27 = re.findall(r'm=  27 \(odd\) bound\*sqrt\(m\)/2\^m = (0\.[0-9]+)', inputs26.text('/home/agent3/lean/lift-check/even/below/plan/run-best-200.out'))
print('plan output run-best-200.out at 25, 27:', pl25, pl27, '; mine to the nearest:', fmt5(nearest5(full[25]['b'], 25)), fmt5(nearest5(full[27]['b'], 27)),
      '; with the plan inputs:', fmt5(nearest5(v2[25]['b'], 25)), fmt5(nearest5(v2[27]['b'], 27)))
po = inputs26.text('/home/agent3/lean/lift-check/even/below/plan/run-best-200.out')
okrows = True
for m in list(EV):
    w = re.findall(r'm= +%d bound\*sqrt\(m\)/2\^m = ([0-9.]+) .*worst row \(([0-9, ]+)\)' % m, po)
    assert len(w) == 1
    same = tuple(int(x) for x in w[0][1].split(',')) == full[m]['bigrows'][0]
    okrows = okrows and same
check('the largest row of each of the seven sizes is the plan worst row', okrows)

print('\n=== b(24) and the joined values b(18), b(20), b(22): other standings, and how far each may rise alone')
v, e2 = build(inp, upto=38, b24=3261692, keep_rows=False)
check('with b(24) = 3261692 (T24 Corollary B24) no X(m), m = 26..38, changes', all(v[m]['X'] == full[m]['X'] for m in EV))
check('with b(24) = 3261692 no b(r), r odd 25..37, changes', all(v[m]['b'] == full[m]['b'] for m in range(25, 38, 2)))
print('   os(r) that change with b(24) = 3261692:', [(m, full[m]['os'], v[m]['os'], v[m]['osrows']) for m in range(25, 38, 2) if v[m]['os'] != full[m]['os']])
v, e2 = build(inp, upto=38, b24=2 ** 24, keep_rows=False)
print('with the trivial b(24) = 2^24: X(m) =', [v[m]['X'] for m in EV], 'closes:', [v[m]['closes'] for m in EV])
# the four numbers that T24's Remark B quotes in the places of the joined values: O(18) = 9278 (T18's Theorem A18),
# O(20) = 35538 (T20's Corollary B20), b(22) = 851172 (T22's Corollary B22); and T24's Corollary B24: 3261692
t24 = inputs26.text(inputs26.T24)
q1 = re.findall(r"with T18's own 9278 for O\(18\)", t24)
q2 = re.findall(r"with T20's Corollary B20 \(35538 for O\(20\)\)", t24)
q3 = re.findall(r"with T22's Corollary B22 \(851172 for b\(22\)\)", t24)
q4 = re.findall(r"β\(24\) ≤ 3261692/16777216", t24)
check('the four numbers stand in T24 (Remark B, Corollary B24) as I quote them', len(q1) == 1 and len(q2) == 1 and len(q3) == 1 and len(q4) >= 1,
      str((len(q1), len(q2), len(q3), len(q4))))
inp4 = copy.deepcopy(inp)
inp4['b'][18] = Z(18) + 9278
inp4['b'][20] = Z(20) + 35538
inp4['b'][22] = 851172
v4, e4 = build(inp4, upto=38, b24=3261692, keep_rows=False, check_exact=False)
print('with b(18) = %d, b(20) = %d, b(22) = 851172, b(24) = 3261692 in the places of the four joined values:' % (inp4['b'][18], inp4['b'][20]))
print('   X(m) =', [v4[m]['X'] for m in EV], '; minus mine:', [v4[m]['X'] - full[m]['X'] for m in EV])
print('   shares rounded up:', [fmt5(share5(v4[m]['X'], m)) for m in EV], '; largest rows', [v4[m]['bigrows'] for m in EV])
check('with these four numbers all seven sizes still close', all(v4[m]['closes'] for m in EV))


def closes_x(kind, r, val):
    inp3 = copy.deepcopy(inp)
    kw = {}
    if kind == 'b' and r == 24:
        kw['b24'] = val
    else:
        inp3[kind][r] = val
    v, _ = build(inp3, upto=38, keep_rows=False, check_exact=False, **kw)
    return all(v[m]['closes'] for m in EV), all(v[m]['X'] == full[m]['X'] for m in EV)


todo = [('b', r) for r in (24, 23, 22, 21, 20, 19, 18, 17, 16, 14, 12, 10, 8, 6)] + [('NP', r) for r in (24, 22, 20, 18, 16)] \
    + [('NU', 23), ('NU', 21)]
for kind, r in todo:
    base = env.bd[r] if kind == 'b' else (env.NPd[r] if kind == 'NP' else env.NUd[r])
    out = []
    for which in (0, 1):          # 0: all seven close; 1: no X(m) changes
        lo, hi = base, 2 ** r
        if closes_x(kind, r, hi)[which]:
            out.append('the trivial 2^%d' % r)
            continue
        while hi - lo > 2:
            mid = (lo + hi) // 2
            mid -= mid % 2
            if mid == lo:
                mid += 2
            if closes_x(kind, r, mid)[which]:
                lo = mid
            else:
                hi = mid
        out.append('%d (+%d, %.2f per cent)' % (lo, lo - base, 100.0 * (lo - base) / base))
    print('%s(%d) = %d raised alone: all seven sizes close while it is <= %s; no X(m) changes while it is <= %s' % (kind, r, base, out[0], out[1]))

print('\nFAILED CHECKS:', FAIL if FAIL else 'none')
