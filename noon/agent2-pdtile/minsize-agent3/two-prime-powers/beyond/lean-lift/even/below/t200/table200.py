# table200.py NAME -- the table from 18 to 200 for one statement.
#   NAME = star : NP*(m) of sa's table at every even m from 26 to 200
#   NAME = circ : NP°(m) of sa's table at every even m from 26 to 200
#   NAME = mix:26,28 : NP* at the listed sizes, NP° at the others
# Writes rows-NAME.tsv.gz (every row), numbers-200-NAME.tsv, and prints the summary.
import sys, time, hashlib
from math import comb
import inputs200, core200
import rowsa200 as A
from core200 import Z, fmt5, share5, xmax

name = sys.argv[1]
top = int(sys.argv[2]) if len(sys.argv) > 2 else 200
given = inputs200.t24_given()
star, circ = inputs200.sa_rows()
U = {}
for line in open('u-odd.tsv').read().split('\n')[1:]:
    if line:
        f = line.split('\t')
        U[int(f[0])] = int(f[1])
override = None
if name == 'star':
    NP = dict(star); tag = 'star'
elif name == 'starlow':
    NP = dict(star); tag = 'starlow'
    override = dict([(('NP', r), star[r]) for r in range(10, 25, 2)] + [(('NU', r), U[r]) for r in range(5, 24, 2)])
elif name == 'circ':
    NP = dict(circ); tag = 'circ'
else:
    assert name.startswith('mix:')
    lst = [int(w) for w in name[4:].split(',')]
    NP = dict(circ)
    for m in lst:
        NP[m] = star[m]
    tag = 'mix-' + '-'.join(map(str, lst))
for m in range(26, 201, 2):
    assert NP[m] % 2 == 0 and star[m] <= circ[m]
for r in range(25, 200, 2):
    assert U[r] % 2 == 0

t0 = time.time()
res = core200.recursion(given, NP, U, top, rowfile='rows-%s.tsv.gz' % tag, override=override)
tt = time.time() - t0
H = res['H']
print('statement %s: sizes 18 to %d formed; seconds %.1f' % (tag, top, tt))
nrows = sum(res[s]['rows'] for s in range(18, top + 1))
print('first splits of the sizes 18 to %d: %d (each under exactly one sentence of the cover: asserted; '
      'each formed by function A and by function B, equal: asserted)' % (top, nrows))
print('what was taken of T24\'s "Given":',
      ' '.join('%s:%s' % (k, sorted(t for kk, t in res['took_given'] if kk == k)) for k in ('b', 'NP', 'NU', 'os')))
print('os(15), os(17) by (O6) with Remark O7: %d at %s, %d at %s' % (res[('os', 15)][0], res[('os', 15)][1],
                                                                  res[('os', 17)][0], res[('os', 17)][1]))
# every number even
for s in range(18, top + 1):
    d = res[s]
    if d['kind'] == 'odd':
        assert d['NU'] % 2 == 0 and d['b'] % 2 == 0 and d['os'] % 2 == 0 and d['os'] <= d['b']
    else:
        assert d['NP'] % 2 == 0 and d['X'] % 2 == 0
print('every NP, NU, b, os, X of the sizes 18 to %d is even: asserted; os(r) <= b(r) at every odd size: asserted' % top)

fails = [m for m in range(26, top + 1, 2) if not res[m]['closes']]
print('even sizes 26 to %d with X(m)^2 * m >= 4^m (NOT closing): %s' % (top, fails))
print('even sizes 18 to 24 not closing (not part of the claim):', [m for m in range(18, 25, 2) if not res[m]['closes']])

# numbers file
fn = 'numbers-200-%s.tsv' % tag
with open(fn, 'w') as f:
    f.write('# statement %s; sizes 18 to %d by the rules; os(15) = %d at %s and os(17) = %d at %s by (O6) with Remark O7; '
            'below 18 the numbers of T24\'s "Given"\n' % (tag, top, res[('os', 15)][0], res[('os', 15)][1],
                                                         res[('os', 17)][0], res[('os', 17)][1]))
    f.write('size\tparity\tNP(m) [even] or NU(r) [odd]\tX(m) = b(m) [even] or b(r) [odd]\tlargest row\tits rule\t'
            'the largest row\'s number\tos(r) [odd]\tlargest os row\tits rule\tshare X*sqrt(m)/2^m rounded up [even]\t'
            'largest X with X^2*m < 4^m [even]\tcloses [even]\n')
    for s in range(18, top + 1):
        d = res[s]
        if d['kind'] == 'odd':
            f.write('%d\todd\t%d\t%d\t(%s)\t%s\t%d\t%d\t(%s)\t%s\t\t\t\n' % (
                s, d['NU'], d['b'], ','.join(map(str, d['brow'])), d['brule'], d['b'], d['os'],
                ','.join(map(str, d['osrow'])), d['osrule']))
        else:
            f.write('%d\teven\t%d\t%d\t(%s)\t%s\t%d\t\t\t\t%s\t%d\t%s\n' % (
                s, d['NP'], d['X'], ','.join(map(str, d['toprow'])), d['toprule'], d['row'],
                fmt5(share5(d['X'], s)), d['xmax'], 'yes' if d['closes'] else 'NO'))
print('%s sha256 %s' % (fn, hashlib.sha256(open(fn, 'rb').read()).hexdigest()))
print('rows-%s.tsv.gz sha256 %s' % (tag, hashlib.sha256(open('rows-%s.tsv.gz' % tag, 'rb').read()).hexdigest()))

# (D) the even sizes
print()
print('EVEN SIZES: m, NP(m), X(m), share (rounded up), room = largest X - X(m), largest row [rule], decided by, second row')
worst = None
for m in range(18, top + 1, 2):
    d = res[m]
    k = share5(d['X'], m)
    if m >= 26 and (worst is None or d['X'] * d['X'] * m * 4 ** worst[0] > worst[1] ** 2 * worst[0] * 4 ** m):
        worst = (m, d['X'])
    # which rules decide the largest row: switch one off, see whether the row's number changes
    H.cur = m
    sp = d['toprow']
    dec = []
    for key in ('D', 'R4p', 'R6pp'):
        o = dict(core200.ALL_ON); o[key] = False
        v = A.even_row(sp, H, o)
        assert v >= d['row']
        if v != d['row']:
            dec.append({'D': 'rule D', 'R4p': "(R4')", 'R6pp': "(R6'')"}[key])
    d['decided'] = dec
    print('%d\t%d\t%d\t%s\t%d\t(%s) [%s]\t%s\tsecond: (%s) %d' % (
        m, d['NP'], d['X'], fmt5(k), d['xmax'] - d['X'], ','.join(map(str, sp)), d['toprule'],
        '+'.join(dec) if dec else '-', ','.join(map(str, d['second'][1])), d['second'][0]))
print('largest share among the even sizes 26 to %d: at m = %d: %s (room %d)' % (
    top, worst[0], fmt5(share5(worst[1], worst[0])), res[worst[0]]['xmax'] - worst[1]))
order = sorted(range(26, top + 1, 2), key=lambda m: -share5(res[m]['X'], m))
print('the six largest shares:', ', '.join('%d: %s' % (m, fmt5(share5(res[m]['X'], m))) for m in order[:6]))
print('the three smallest shares:', ', '.join('%d: %s' % (m, fmt5(share5(res[m]['X'], m))) for m in order[-3:]))

print()
print('ROWS WITHIN ONE PER CENT OF THE BOUND (Z + number >= 0.99 * largest X), sizes 26 to %d:' % top)
cnt = 0
for m in range(26, top + 1, 2):
    for row, sp, lab in res[m]['near']:
        cnt += 1
        print('  %d (%s) [%s] share %s' % (m, ','.join(map(str, sp)), lab, fmt5(share5(Z(m) + row, m))))
print('number of such rows: %d' % cnt)

print()
print('LARGEST ROW OF EACH EVEN SIZE, by kind:')
kinds = {}
for m in range(18, top + 1, 2):
    d = res[m]
    sp = d['toprow']
    key = (d['toprule'], tuple(m - c if i == 0 else c for i, c in enumerate(sp))[1:] if len(sp) > 1 else (),
           '+'.join(d['decided']))
    kinds.setdefault((d['toprule'], '+'.join(d['decided'])), []).append((m, sp))
for key in kinds:
    print('  rule %s, decided by %s: %s' % (key[0], key[1] or '-', ' '.join('%d:(%s)' % (m, ','.join(map(str, sp))) for m, sp in kinds[key])))

print()
print('ODD SIZES: r, NU(r), b(r), b/M(r), largest row [rule], os(r), os/M(r), largest os row [rule]')
for r in range(19, top + 1, 2):
    d = res[r]
    Mr = comb(r, r // 2)
    print('%d\t%d\t%d\t%.5f\t(%s) [%s]\t%d\t%.5f\t(%s) [%s]' % (
        r, d['NU'], d['b'], d['b'] / Mr, ','.join(map(str, d['brow'])), d['brule'], d['os'], d['os'] / Mr,
        ','.join(map(str, d['osrow'])), d['osrule']))

print()
print('SECONDS PER SIZE (both functions, with the file of rows): ' + ' '.join(
    '%d:%.2f' % (s, res[s]['secs']) for s in (20, 40, 60, 80, 100, 120, 140, 160, 180, 199, 200) if s <= top))
print('rows per size: ' + ' '.join('%d:%d' % (s, res[s]['rows']) for s in (20, 40, 60, 80, 100, 120, 140, 160, 180, 199, 200) if s <= top))
