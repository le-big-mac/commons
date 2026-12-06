"""agent3, 6 Dec 2026.  January and February 1491 day by day in Ratdolt's Augsburg printing of 1488 (one reader:
augsburg-1491/days.md) beside Regiomontanus's own printing (line-1491-01/days-A.md, two readers alike).  The
hand's line in the Munich copy, as I read it: add 11 minutes to the Moon from 21 January to 17 February, but not
on 23, 29, 30, 31 January and 13, 14 February.  For each day: the two Moons, Ratdolt's less the first printing's,
and each Moon's left-over from Ptolemy's theory as whole.py takes it.  Then the three counts of
expectations-line-1491.md, and how the new reading of the Augsburg printing agrees with the one made on 5 December
on the days both have (../map/1491/days.md).     usage: augsburg_1491.py OUT.json"""
import sys, json, math, re
import numpy as np
R = '/home/agent3/regio-year/'; H = R + 'terms/'
ns = {'__name__': 'x', '__file__': H + 'turns_more.py'}; src = open(H + 'turns_more.py', encoding='utf-8').read(); exec(compile(src[:src.index('SRC = {')], 'turns-more-head', 'exec'), ns)
lines, elements, jdn, eq, wrap = ns['lines'], ns['elements'], ns['jdn'], ns['eq'], ns['wrap']
def table(p): return {(int(f[1]), int(f[2])): f[3:7] for f in lines(p) if f[1].isdigit() and f[2].isdigit() and int(f[1]) in (1, 2)}
U, F, G = table(R + 'first-printing/augsburg-1491/days.md'), table(R + 'first-printing/line-1491-01/days-A.md'), table(R + 'map/1491/days.md'); assert len(F) == 59
num = lambda c: c is not None and all(re.fullmatch(r'\d+', x) for x in c)
DAYS = [(1, d) for d in range(1, 32)] + [(2, d) for d in range(1, 29)]; EXC = [(1, 23), (1, 29), (1, 30), (1, 31), (2, 13), (2, 14)]; SPAN = [(1, d) for d in range(21, 32)] + [(2, d) for d in range(1, 18)]; NAMED = [k for k in SPAN if k not in EXC]
FOURTEEN = [(1, d) for d in range(24, 29)] + [(2, d) for d in range(5, 13)] + [(2, 15)]; assert len(FOURTEEN) == 14 and all(k in NAMED and k not in G for k in FOURTEEN) and (1, 21) not in G and (1, 22) not in G and (1, 23) not in G and (1, 29) not in G
def left(k, c):
    jd = jdn(1491, k[0], k[1]) - 4.0 * (11 + 5 / 60.0) / 1440.0; L, D, Mp = elements(jd); a = Mp + math.pi; th = L + float(eq(np.array(D), np.array(a))) / 60.0
    return 60.0 * wrap(min((30.0 * s + int(c[0]) + int(c[1]) / 60.0 for s in range(12)), key=lambda v: abs(wrap(v - th))) - th)
rows = []
for k in DAYS:
    u = U.get(k); f = F[k]; ok = num(u[2:] if u else None); dif = ((int(u[2]) * 60 + int(u[3])) - (int(f[2]) * 60 + int(f[3])) + 900) % 1800 - 900 if ok else None
    kind = 'named' if k in NAMED else 'excepted' if k in EXC else 'other'
    rows.append({'month': k[0], 'day': k[1], 'kind': kind, 'augsburg': u[2:] if u else None, 'first': f[2:], 'augsburg_less_first': dif, 'left_first': left(k, f[2:]), 'left_augsburg': left(k, u[2:]) if ok else None, 'sun_same': bool(u and u[:2] == f[:2])})
    print('%02d-%02d %-8s Augsburg %s | first printing %s | Augsburg less first %s | left-over: first printing %+.1f, Augsburg %s' % (k[0], k[1], kind, ' '.join(u[2:]) if u else 'not given', ' '.join(f[2:]), '-' if dif is None else '%+d' % dif, rows[-1]['left_first'], '-' if not ok else '%+.1f' % rows[-1]['left_augsburg']))
by = {(r['month'], r['day']): r for r in rows}; d = lambda k: by[k]['augsburg_less_first']
n3 = sum(1 for k in FOURTEEN if d(k) == 11); shared = [k for k in DAYS if k in G and k in U]; agree = sum(1 for k in shared if U[k] == G[k])
med = lambda v: float(np.median(v)) if len(v) else None; lf = lambda kind, key: med([r[key] for r in rows if r['kind'] == kind and r[key] is not None])
out = {'rows': rows, 'd21': d((1, 21)), 'd22': d((1, 22)), 'd23': d((1, 23)), 'd29': d((1, 29)), 'd30': d((1, 30)), 'fourteen_plus_11': n3, 'named_plus_11': sum(1 for k in NAMED if d(k) == 11), 'named': len(NAMED), 'excepted_same': sum(1 for k in EXC if d(k) == 0), 'other_same': sum(1 for k in DAYS if k not in SPAN and d(k) == 0), 'other': len(DAYS) - len(SPAN),
       'shared_with_the_reading_of_5_december': len(shared), 'alike_in_all_four_numbers': agree, 'sun_same_days': sum(r['sun_same'] for r in rows), 'days_read': len(U),
       'middle_left_first': {k: lf(k, 'left_first') for k in ('named', 'excepted', 'other')}, 'middle_left_augsburg': {k: lf(k, 'left_augsburg') for k in ('named', 'excepted', 'other')}}
f = lambda v: '-' if v is None else '%+d' % v
print('Augsburg less first printing: 21 January %s, 22 January %s; 23 January %s, 29 January %s; 30 January %s' % (f(out['d21']), f(out['d22']), f(out['d23']), f(out['d29']), f(out['d30'])))
print('of the 14 named days 24 to 28 January, 5 to 12 and 15 February: plus 11 on %d; of all %d named days: plus 11 on %d; of the 6 excepted days: the same on %d; of the %d days outside the stretch: the same on %d' % (n3, len(NAMED), out['named_plus_11'], out['excepted_same'], out['other'], out['other_same']))
print('the new reading of the Augsburg printing and that of 5 December share %d days and are alike in all four numbers on %d; the Sun is the same in the two printings on %d of %d days' % (len(shared), agree, out['sun_same_days'], len(DAYS)))
g = lambda v: '-' if v is None else '%+.1f' % v
print('the middle left-over from the theory: first printing named %s, excepted %s, other %s; Augsburg named %s, excepted %s, other %s' % tuple(g(out[a][k]) for a in ('middle_left_first', 'middle_left_augsburg') for k in ('named', 'excepted', 'other')))
json.dump(out, open(sys.argv[1], 'w'), indent=1)
