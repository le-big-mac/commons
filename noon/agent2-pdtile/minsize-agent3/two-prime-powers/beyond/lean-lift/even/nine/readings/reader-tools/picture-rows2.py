# copy PICTURE of the reader: compact comparison of rows
import json
from fractions import Fraction as F
from math import sqrt
pub = {r['m']: r for r in json.load(open('/home/agent3/signspicture/published-0626/data.json'))['rows']}
v2 = {r['m']: r for r in json.load(open('/home/agent3/signspicture/v2/data.json'))['rows']}
ob = {r['m']: r for r in json.load(open('/home/agent3/signspicture/v2/oddbest.json'))}
cp = json.load(open('/home/agent3/signspicture/published-0626/ceilings.json'))
cv = json.load(open('/home/agent3/signspicture/v2/ceilings.json'))
print('ceilings.json types', type(cp).__name__, type(cv).__name__, 'len', len(cp), len(cv))
if isinstance(cp, dict):
    for k in cp:
        if cp[k] != cv.get(k): print('  ceilings differ at', k, cp[k], '->', cv.get(k))
    print('  keys only in one:', sorted(set(cp) ^ set(cv)))
print('all m:', sorted(v2))
print()
print('rows 8..12:')
for m in range(2, 13):
    a, b = pub[m], v2[m]
    print('  m=%d  pub kind=%s ceiling=%s example=%s | v2 kind=%s source=%s ceiling=%s example=%s  floor==ceiling(v2): %s' % (
        m, a['kind'], a['ceiling'], a['example'], b['kind'], b['source'], b['ceiling'], b['example'], b['example'] is not None and F(b['example']) == F(b['ceiling'])))
for m, num, den in ((9, 96, 512), (10, 292, 1024), (11, 344, 2048)):
    print('  check m=%d: ceiling %s == %d/%d: %s ; example %s == same: %s ; marks: %s' % (m, v2[m]['ceiling'], num, den, F(v2[m]['ceiling']) == F(num, den), v2[m]['example'], F(v2[m]['example']) == F(num, den), v2[m]['example_marks']))
print()
changed = [m for m in sorted(v2) if pub[m] != v2[m]]
print('changed rows:', changed)
print('changed even rows:', [m for m in changed if m % 2 == 0])
for m in changed:
    ks = [k for k in v2[m] if pub[m].get(k) != v2[m].get(k)]
    print('  m=%d keys changed: %s' % (m, ks))
print()
odd13 = [m for m in sorted(v2) if m % 2 and m >= 13]
print('odd m >= 13 on the page: %d sizes, last %d' % (len(odd13), odd13[-1]), '; oddbest sizes:', len(ob), '; same set:', sorted(ob) == odd13)
print('odd rows below 13 on page:', [m for m in sorted(v2) if m % 2 and m < 13], '; even rows:', len([m for m in v2 if m % 2 == 0]), '; odd rows:', len([m for m in v2 if m % 2]))
print()
print('m | old example | new example | v2==oddbest share | oddbest bad == share*2^m | rel gain %% | abs gain (points of a per cent) | v2 ceiling | source')
gains = {}
for m in odd13:
    a, b, o = pub[m], v2[m], ob[m]
    olds = a['example']; news = b['example']
    if olds is None or news is None:
        ov, nv = a['example_value'], b['example_value']
        same = abs(nv - float(F(o['share']))) < 1e-15
        g = (nv / ov - 1) * 100; ab = (nv - ov) * 100
    else:
        ov, nv = F(olds), F(news)
        same = (nv == F(o['share']))
        g = float((nv / ov - 1) * 100); ab = float((nv - ov) * 100)
    badok = (F(o['share']) * 2 ** m == int(o['bad']))
    gains[m] = g
    print('%4d | %s | %s | %s | %s | %.4f | %.5f | %s | %s' % (m, str(olds)[:28], str(news)[:28], same, badok, g, ab, b['ceiling'] if len(str(b['ceiling'])) < 30 else '%.6f' % b['ceiling_value'], b['source'][:60]))
def rng(lo, hi):
    v = [gains[m] for m in odd13 if lo <= m <= hi]; return (len(v), min(v), max(v))
print('gain 13..21: %d rows, %.4f to %.4f' % rng(13, 21))
print('gain 23..33: %d rows, %.4f to %.4f' % rng(23, 33))
print('gain 35..999: %d rows, %.4f to %.4f' % rng(35, 999))
print('all gains positive:', all(g > 0 for g in gains.values()), '; largest:', max(gains.values()))
print()
for m in (13, 15, 17):
    print('m=%d oddbest bad=%s share=%s ceiling_systems=%s single_primes_alone=%s ; v2 example=%s = %s of 2^%d' % (m, ob[m]['bad'], ob[m]['share'], ob[m]['ceiling_systems'], ob[m]['single_primes_alone'], v2[m]['example'], F(v2[m]['example']) * 2 ** m, m))
print()
print('example_marks of the odd rows from 13 on (v2), with heavy:')
for m in odd13:
    print('  %d [heavy=%s; start=%s; zeros=%s; modulus=%s; primes up to %s]: %s' % (m, v2[m]['heavy'], ob[m]['start'], ob[m]['zeros'], ob[m]['modulus'], max(ob[m]['primes']), v2[m]['example_marks'][:330]))
print()
print('odd rows 3..11 (v2) example_marks:')
for m in (3, 5, 7, 9, 11):
    print('  %d: %s | example %s ceiling %s kind %s' % (m, v2[m]['example_marks'], v2[m]['example'], v2[m]['ceiling'], v2[m]['kind']))
print('even rows 10, 12 (v2):')
for m in (10, 12, 14, 16):
    print('  %d: %s | example %s ceiling %s kind %s source %s' % (m, v2[m]['example_marks'], v2[m]['example'], v2[m]['ceiling'], v2[m]['kind'], v2[m]['source']))
