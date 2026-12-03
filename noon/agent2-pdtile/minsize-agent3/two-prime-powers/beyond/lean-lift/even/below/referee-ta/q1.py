# Referee ta, T200, run 1: U(r); the whole table 18..200 in both statements; my files of numbers and of rows.
# Run before any number file, row file or output of the author is opened.
import sys, time, gzip
sys.path.insert(0, '/home/agent3/lean/lift-check/even/below/referee-ta')
from rtab3 import *

t0 = time.time()
bad = 0


def res(ok, text):
    global bad
    if not ok:
        bad += 1
    print('RESULT %s: %s' % ('holds' if ok else 'FAILS', text))


# ---- U(r): the grouped count against the listing of the smaller table and against R's printed numbers
RU, RC = read_r_U()
ok = all(U_fast(m) == (RU[m], RC[m]) for m in range(5, 40, 2))
res(ok, "U(5..39) and the eighteen counts of patterns by the grouped count equal R's printed numbers")
ok = all(U_fast(m) == rtab.U_of(m) for m in range(5, 46, 2))
res(ok, 'grouped count equals the listing of every pattern (rtab.U_of) for every odd m from 5 to 45, value and count')
res(all(U_fast(m)[0] % 2 == 0 for m in range(5, 200, 2)), 'U(r) even for every odd r from 5 to 199')
print('U(41) =', U_fast(41)[0], '; U(199) =', U_fast(199)[0], '; patterns at 199:', U_fast(199)[1])
with open('my-u-odd.tsv', 'w') as f:
    for r in range(5, 200, 2):
        f.write('%d\t%d\t%d\n' % (r, U_fast(r)[0], U_fast(r)[1]))
print('U done %.1f s' % (time.time() - t0))

star, circ = read_sa()
res(all(v % 2 == 0 for v in star.values()) and all(v % 2 == 0 for v in circ.values()), "sa's NP*(m) and NP°(m) even for every even m from 10 to 200")
res(all(circ[m] >= star[m] for m in star), 'NP°(m) >= NP*(m) at every m')
print('NP*(26..40):', [star[m] for m in range(26, 41, 2)])
print('NP°(26..40):', [circ[m] for m in range(26, 41, 2)])

EV = list(range(26, 201, 2))
OD = list(range(19, 200, 2))
for name, tab in (('star', star), ('circ', circ)):
    t1 = time.time()
    S, R = run_I(18, 200, npfun=lambda m: tab[m], keep=True)
    print('=== statement', name, ': run %.1f s' % (time.time() - t1))
    nrows = sum(R[m]['n'] for m in range(18, 201))
    print('rows 18..200:', nrows, '; even sizes 26..200:', sum(R[m]['n'] for m in EV), '; odd sizes 19..199:', sum(R[m]['n'] for m in OD),
          '; even sizes 18..200:', sum(R[m]['n'] for m in range(18, 201, 2)))
    fail = [m for m in EV if not closes(R[m]['X'], m)]
    res(not fail, 'X(m)^2 * m < 4^m at each of the %d even sizes 26..200 (not closing: %s)' % (len(EV), fail))
    res(all(S.b[r] % 2 == 0 for r in range(1, 201)) and all(S.NP[r] % 2 == 0 for r in range(2, 201, 2)) and all(S.NUo[r] % 2 == 0 for r in range(1, 200, 2))
        and all(S.os[r] % 2 == 0 for r in range(3, 200, 2)) and all(Z(r) % 2 == 0 for r in range(2, 201, 2)),
        'every b(1..200), NP(2..200), NU(1..199), os(3..199) and Z(2..200) is even')
    res(all(S.os[r] <= S.b[r] for r in range(3, 200, 2)), 'os(r) <= b(r) at every odd size up to 199')
    res(getattr(S, 'capped', []) == [], 'below the start no rule number for os is above the given b (os(15), os(17) = %d, %d)' % (S.os[15], S.os[17]))
    gt = S.given_taken
    print('taken of T24 Given: b', sorted(r for n, r in gt if n == 'b' and r < 18), '; NP', sorted(r for n, r in gt if n == 'NP' and r <= 24),
          '; NU', sorted(r for n, r in gt if n == 'NU' and r <= 23), '; os', sorted(r for n, r in gt if n == 'os' and r <= 13))
    # numbers file
    with open('my-numbers-%s.tsv' % name, 'w') as f:
        f.write('# os(15)=%d os(17)=%d\n' % (S.os[15], S.os[17]))
        for m in range(18, 201):
            q = R[m]
            if m % 2 == 0:
                t = q['at']
                f.write('\t'.join(map(str, [m, q['n'], q['NP'], q['X'], ';'.join(str(a['split']) for a in t), t[0]['by'], q['big'], fmt5(share_up(q['X'], m)),
                                            largestX(m), closes(q['X'], m)])) + '\n')
            else:
                f.write('\t'.join(map(str, [m, q['n'], q['NU'], q['b'], ';'.join(map(str, q['at'])), q['os'], ';'.join(map(str, q['osat']))])) + '\n')
    # rows file
    kinds = {}
    near = []
    with gzip.open('my-rows-%s.tsv.gz' % name, 'wt', compresslevel=3) as f:
        for m in range(18, 201):
            q = R[m]
            for x in q['rows']:
                if m % 2 == 0:
                    last = Z(m) + x['num']
                    mark = '*' if x['num'] == q['big'] else ''
                    kinds[x['kind']] = kinds.get(x['kind'], 0) + 1
                    if m >= 26 and last * last * m * 10000 >= 9801 * 4 ** m:
                        near.append((m, x['split'], fmt5(share_up(last, m))))
                else:
                    last = x['osn']
                    mark = ('*' if x['num'] == q['b'] else '') + ('o' if x['osn'] == q['os'] else '')
                f.write('%d\t%s\t%s\t%s\t%d\t%d\t%d\t%d\t%d\t%d\t%s\n' % (m, ','.join(map(str, x['split'])), x['kind'], x['by'], x['E'], x['II'], x['III'], x['N'], x['num'], last, mark))
    print('kinds of rows at the even sizes 18..200:', kinds)
    print('rows of the even sizes 26..200 within one per cent of the bound:', near)
    # what the text prints
    print('X(26..40):', [R[m]['X'] for m in range(26, 41, 2)])
    print('b(18), b(20), b(22), b(24):', [S.b[r] for r in (18, 20, 22, 24)], '; os(15), os(17):', S.os[15], S.os[17])
    sh = {m: share_up(R[m]['X'], m) for m in EV}
    order = sorted(EV, key=lambda m: -sh[m])
    print('largest shares:', [(m, fmt5(sh[m])) for m in order[:6]], '; smallest:', [(m, fmt5(sh[m])) for m in order[-3:]])
    # exact order of the shares
    ex = sorted(EV, key=lambda m: -(R[m]['X'] ** 2 * m * 4 ** (200 - m)))
    print('six largest shares, exact order:', ex[:6])
    dec = [m for m in EV if m >= 42 and share_frac_cmp(R[m]['X'], m, R[m - 2]['X'], m - 2) >= 0]
    print('even sizes from 42 on where the exact share does not fall against the size before:', dec)
    print('room at 26, 30, 40, 100, 200:', [largestX(m) - R[m]['X'] for m in (26, 30, 40, 100, 200)])
    print('largest rows:', [(m, [a['split'] for a in R[m]['at']], R[m]['at'][0]['by']) for m in range(18, 201, 2)])
    oddat = [r for r in OD if R[r]['at'] != [(r - 2, 1, 1)]]
    osat = [r for r in OD if R[r]['osat'] != [(r - 5, 5)]]
    print('odd sizes where the largest row is not (r-2,1,1) alone:', oddat, '; where the largest os row is not (r-5,5) alone:', [(r, R[r]['osat']) for r in osat])
    res(all(R[r]['b'] == R[r]['NU'] + Z(r - 1) + S.NP[r - 1] for r in OD), 'b(r) = NU(r) + Z(r-1) + NP(r-1) at every odd r from 19 to 199')
    res(all(R[r]['os'] == R[r]['NU'] + 8 * S.b[r - 5] for r in OD if r >= 23), 'os(r) = NU(r) + 8*b(r-5) at every odd r from 23 to 199')
    for r in (23, 25, 199):
        print('  r', r, 'b/M %.5f os/M %.5f NU/M %.3f' % (R[r]['b'] / M(r), R[r]['os'] / M(r), R[r]['NU'] / M(r)))
    fb = [r for r in OD if r >= 27 and R[r]['b'] * M(r - 2) >= R[r - 2]['b'] * M(r)]
    fo = [r for r in OD if r >= 27 and R[r]['os'] * M(r - 2) >= R[r - 2]['os'] * M(r)]
    print('odd r from 27 on where b(r)/M(r) does not fall:', fb, '; where os(r)/M(r) does not fall:', fo)
    import pickle
    pickle.dump(dict(b=S.b, NP=S.NP, NUo=S.NUo, os=S.os, X={m: R[m]['X'] for m in range(18, 201, 2)},
                     at={m: ([a['split'] for a in R[m]['at']] if m % 2 == 0 else R[m]['at']) for m in range(18, 201)},
                     osat={r: R[r]['osat'] for r in OD}), open('my-%s.pkl' % name, 'wb'))
    del S, R
print('RESULT lines FAILS:', bad, '; time %.1f s' % (time.time() - t0))
