# tbvar.py : variants of the recursion (referee tb): other standings for b(18), b(20), b(22), b(24); rules switched off; 40, 42
from math import isqrt
import tbrules as R
import tbrun as V

def run(label, b24=3206110, over=None, os_mode='smaller', opt=None, top=38, show_os23=False, lam=None):
    T, oslog = V.base(b24=b24, over=over, os_mode=os_mode)
    if lam is not None:
        for m in range(26, 40, 2):
            T.NP[m] = 2 * ((lam * R.jnp(m)) // (2 * 10 ** 6))
    res = V.recursion(T, top=top, opt=opt)
    X = [res[m]['X'] for m in range(26, top + 1, 2)]
    cl = [x * x * m < 4 ** m for x, m in zip(X, range(26, top + 1, 2))]
    sh = [V.share_up(x, m) for x, m in zip(X, range(26, top + 1, 2))]
    bo = [res[m]['b'] for m in range(25, top + 1, 2)]
    oo = [res[m]['os'] for m in range(25, top + 1, 2)]
    print('--', label)
    print('   X:', X)
    print('   closes:', cl, 'shares(up, 1e-5):', sh)
    print('   b odd:', bo)
    print('   os odd:', oo)
    if show_os23:
        print('   os(15..23) taken:', [T.os[r] for r in range(15, 25, 2)])
    return T, res, X, bo, oo

T0, res0, X0, b0, o0 = run('the theorem\'s numbers')
print('   largest rows:', [res0[m]['at'][0][0] for m in range(26, 39, 2)])
T1, res1, X1, b1, o1 = run('os below 23 from T24 (os(21) = 248462)', os_mode='t24', show_os23=True)
print('   same X:', X1 == X0, 'same b:', b1 == b0, 'same os(25..37):', o1 == o0)
T2, res2, X2, b2, o2 = run('b(24) = 3261692 (T24, Corollary B24)', b24=3261692)
print('   same X:', X2 == X0, 'same b:', b2 == b0, 'os differing at:', [(r, a, c) for r, a, c in zip(range(25, 39, 2), o0, o2) if a != c])
T3, res3, X3, b3, o3 = run('four upper numbers 57898, 220294, 851172, 3261692', b24=3261692, over={18: 57898, 20: 220294, 22: 851172}, show_os23=True)
print('   X differing at:', [(m, a, c) for m, a, c in zip(range(26, 39, 2), X0, X3) if a != c])
print('   b differing at:', [(r, a, c) for r, a, c in zip(range(25, 39, 2), b0, b3) if a != c])
print('   os differing at:', [(r, a, c) for r, a, c in zip(range(25, 39, 2), o0, o3) if a != c])
print('   largest rows:', [res3[m]['at'][0][0] for m in range(26, 39, 2)])
# each of the three alone with b(24) joined
for k, v in ((18, 57898), (20, 220294), (22, 851172)):
    Tk, resk, Xk, bk, ok = run('b(%d) = %d alone' % (k, v), over={k: v})
    print('   X differing at:', [(m, a, c) for m, a, c in zip(range(26, 39, 2), X0, Xk) if a != c])
# the three without 3261692
Tk, resk, Xk, bk, ok = run('three upper numbers for 18, 20, 22 with the joined b(24)', over={18: 57898, 20: 220294, 22: 851172})
print('   X differing at:', [(m, a, c) for m, a, c in zip(range(26, 39, 2), X0, Xk) if a != c])

# the Rules' own numbers at 18..24 (R's Statement 4 with T24's NP, exact b up to 17 and exact odd b): mine
print('== the Rules alone at even sizes below 26 (R, Statement 4, with rule D and (R6\'\')), from a given first size ==')
for first in (24, 22, 20, 18, 16, 14, 12):
    T, oslog = V.base()
    for m in range(first, 26, 2):
        rows, took = R.form(T, m)
        big = max(n for (_, n, _, _) in rows)
        at = [sp for (sp, n, _, _) in rows if n == big]
        T.b[m] = R.Z(m) + big
    vals = [(m, T.b[m]) for m in range(first, 26, 2)]
    res = V.recursion(T)
    X = [res[m]['X'] for m in range(26, 39, 2)]
    cl = [x * x * m < 4 ** m for x, m in zip(X, range(26, 39, 2))]
    print('  rules from', first, ':', vals, '\n     X:', X, '\n     closes:', cl, 'shares:', [V.share_up(x, m) for x, m in zip(X, range(26, 39, 2))])

print('== rules switched off (whole recursion) ==')
for lab, opt in (('without (R6\'\')', {'R6pp': False}), ('without rule D', {'D': False}), ('without (R4\')', {'R4p': False}), ('without Remark O7', {'O7': False})):
    T, res, X, bo, oo = run(lab, opt=opt)
    print('   same X:', X == X0, 'same b:', bo == b0)

print('== 40 and 42 ==')
T, oslog = V.base()
res = V.recursion(T, top=42)
for m in (40, 42):
    lim = isqrt((4 ** m - 1) // m)
    over = [(sp, R.Z(m) + n, R.Z(m) + n - lim) for (sp, n, _, _) in res[m]['rows'] if (R.Z(m) + n) ** 2 * m >= 4 ** m]
    print(m, 'rows', len(res[m]['rows']), 'NP', T.NP[m], 'limit', lim, 'rows above:', over, 'share(up) of largest', V.share_up(res[m]['X'], m))

print('== one factor on J\'s numbers (millionths), all seven ==')
for lam in (1111919, 1111920):
    T, res, X, bo, oo = run('lambda = %d/10^6' % lam, lam=lam)
