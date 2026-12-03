# tb3d.py : counts of first splits; how the shares move; a few more starts and lighter forms (referee tb's program)
import tbrules as R
import tb3
EV = tb3.EVEN
def summ(out):
    X = {m: out[m]['X'] for m in EV}
    lost = [m for m in EV if not X[m] ** 2 * m < 4 ** m]
    sh = {m: tb3.share(X[m], m) for m in EV}
    mx = max(EV, key=lambda m: sh[m])
    return X, lost, (mx, sh[mx]), sh
# number of first splits = number of partitions into at most three parts = round((m+3)^2/12)
tot = sum((2 * (m + 3) ** 2 + 12) // 24 for m in range(18, 201))
print('partitions into at most three parts, sizes 18..200, by the formula round((m+3)^2/12):', tot, '| my rows:', sum(len(R.splits(m)) for m in range(18, 201)),
      '| per size equal:', all(len(R.splits(m)) == (2 * (m + 3) ** 2 + 12) // 24 for m in range(18, 201)), '| at 100, 200:', len(R.splits(100)), len(R.splits(200)))
star, circ, _ = tb3.read_sa(); U = tb3.UCACHE
for w in ('star', 'circ'):
    T, out = tb3.build(w, keep=True); X, lost, mx, sh = summ(out)
    falls = all(sh[m + 2] < sh[m] for m in range(40, 200, 2))
    near = []
    for m in EV:
        L = tb3.limit(m)
        for sp, n, o, p in out[m]['rows']:
            if 100 * (R.Z(m) + n) >= 99 * L: near.append((m, sp))
    print('(%s): share falls with every step from 40 to 200: %s | rows with Z + number at least 0.99 of the largest X allowed: %s | least and largest share from 176 to 200: %s %s'
          % (w, falls, near, min(sh[m] for m in range(176, 201, 2)), max(sh[m] for m in range(176, 201, 2))))
lowS = {m: star[m] for m in range(10, 25, 2)}; nuU = {r: U[r] for r in range(5, 25, 2)}
for first in (6, 4):
    T, out = tb3.build('star', first=first); X, lost, mx, sh = summ(out)
    print('(I*) from %d (T24\'s lemma numbers and os): lost %s largest share %s' % (first, lost, mx))
for first in (18, 16, 14, 12):
    T, out = tb3.build('star', first=first, np_low=lowS, nu_low=nuU); X, lost, mx, sh = summ(out)
    T2, out2 = tb3.build('star', first=first, np_low=lowS, nu_low=nuU, os_given=False); X2, lost2, mx2, sh2 = summ(out2)
    print('(I*) Remark L form from %d: lost %s largest share %s | with no os given: lost %s largest share %s' % (first, lost, mx, lost2, mx2))
for keep in ([20, 24], [20, 22]):
    low = {m: circ[m] for m in range(10, 25, 2) if m not in keep}
    for first in (18, 16, 12):
        for osg in (True, False):
            T, out = tb3.build('circ', first=first, np_low=low, nu_low=nuU, os_given=osg); X, lost, mx, sh = summ(out)
            print('(I°) keeping of T24 only NP%s, NP° elsewhere from 10, U for NU, from %d, os given %s: lost %s largest share %s' % (keep, first, osg, lost, mx))
# the seven sizes 26..38: three statements
T, out = tb3.build('star'); Xs = summ(out)[0]; T, out = tb3.build('circ'); Xc = summ(out)[0]
print('shares at 26..38: (I*)', [tb3.share(Xs[m], m) for m in range(26, 39, 2)], '(I°)', [tb3.share(Xc[m], m) for m in range(26, 39, 2)])
