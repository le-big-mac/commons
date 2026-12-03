# tb3c.py : Remark L, rules switched off, os by the rule, other starts, single lemma numbers replaced (referee tb's program)
import time
import tbrules as R
import tb3
EV = tb3.EVEN
def summ(out):
    X = {m: out[m]['X'] for m in EV}
    lost = [m for m in EV if not X[m] ** 2 * m < 4 ** m]
    sh = {m: tb3.share(X[m], m) for m in EV}
    mx = max(EV, key=lambda m: sh[m])
    return X, lost, (mx, sh[mx])
star, circ, _ = tb3.read_sa()
U = tb3.UCACHE
base = {}
for w in ('star', 'circ'):
    T, out = tb3.build(w); base[w] = (T, out, summ(out)[0])
kinds = {}
T, out = tb3.build('star', keep=True)
for m in range(18, 201, 2):
    for sp, n, o, p in out[m]['rows']:
        k = 'three even' if len(sp) == 3 and all(t % 2 == 0 for t in sp) else ('one element' if len(sp) == 3 and sp[2] == 1 else ('even + two odd' if len(sp) == 3 else 'one or two classes'))
        kinds[k] = kinds.get(k, 0) + 1
print('rows of the even sizes 18..200 by kind:', kinds)
print('== Remark L ==')
lowS = {m: star[m] for m in range(10, 25, 2)}; lowC = {m: circ[m] for m in range(10, 25, 2)}
nuU = {r: U[r] for r in range(5, 25, 2)}
T, out = tb3.build('star', np_low=lowS, nu_low=nuU); X, lost, mx = summ(out)
print('(I*) with NP*(10..24) and U(5..23): lost', lost, 'largest share', mx, '| b(18,20,22,24):', [T.b[r] for r in (18, 20, 22, 24)], '| os(15), os(17):', T.os[15], T.os[17], '| capped:', T.capped)
print('   X(26..40):', [(m, X[m], tb3.share(X[m], m)) for m in range(26, 41, 2)])
print('   X(100), X(200):', X[100], tb3.share(X[100], 100), X[200], tb3.share(X[200], 200))
tk = set()
for m in range(18, 201): tk |= out[m]['took']
print('   taken (sizes below 26): NP', sorted(r for k, r in tk if k == 'NP' and r <= 24), '| NU', sorted(r for k, r in tk if k == 'NU' and r <= 23))
T, out = tb3.build('circ', np_low=lowC, nu_low=nuU); X, lost, mx = summ(out)
print('(I°) with NP°(10..24) and U(5..23): lost', lost, 'largest share', mx)
T, out = tb3.build('circ', np_low=lowC); X, lost, mx = summ(out)
print('(I°) with NP°(10..24) alone: lost', lost, 'largest share', mx)
T, out = tb3.build('circ', np_low=lowS, nu_low=nuU); X, lost, mx = summ(out)
print('(I°) with NP*(10..24) and U(5..23) (NP° from 26 on): lost', lost, 'largest share', mx)
for w in ('star', 'circ'):
    T, out = tb3.build(w, nu_low=nuU); X, lost, mx = summ(out)
    print('(%s) with U(5..23) alone: X unchanged at all 88 sizes: %s' % (w, X == base[w][2]))
print('== which of T24\'s NP(10..24) (I°) can give up for NP° of the same size ==')
for r in range(10, 25, 2):
    T, out = tb3.build('circ', np_low={r: circ[r]}); X, lost, mx = summ(out)
    print('   NP°(%d) = %d for %d alone: lost %s largest share %s' % (r, circ[r], R.read_t24()[1][r], lost, mx))
for keep in ([16], [18], [20], [22], [24], [20, 22], [18, 20], [16, 20], [20, 24], [16, 18, 20], [18, 20, 22], [16, 18, 20, 22], [18, 20, 22, 24], [16, 18, 20, 22, 24]):
    low = {m: circ[m] for m in range(10, 25, 2) if m not in keep}
    T, out = tb3.build('circ', np_low=low, nu_low=nuU); X, lost, mx = summ(out)
    print('   (I°) keeping of T24 only NP(%s) (NP° at the other sizes from 10, U for NU): lost %s largest share %s' % (keep, lost, mx))
print('== rules switched off ==')
for w in ('star', 'circ'):
    for lab, opt in (('rule D', {'D': False}), ('(R6\'\')', {'R6pp': False}), ('(R4\')', {'R4p': False}), ('Remark O7', {'O7': False})):
        T, out = tb3.build(w, opt=opt); X, lost, mx = summ(out)
        chg = [m for m in EV if X[m] != base[w][2][m]]
        bchg = [r for r in range(19, 200, 2) if T.b[r] != base[w][0].b[r]]
        ochg = [r for r in range(19, 200, 2) if T.os[r] != base[w][0].os[r]]
        print('(%s) without %s: X changes at %d sizes (first %s); not closing at %d sizes (first %s); largest share %s; b changes at %d odd sizes, os at %d; os(15), os(17) = %d, %d'
              % (w, lab, len(chg), chg[:1], len(lost), lost[:1], mx, len(bchg), len(ochg), T.os[15], T.os[17]))
print('== no os given ==')
for w in ('star', 'circ'):
    T, out = tb3.build(w, os_given=False); X, lost, mx = summ(out)
    print('(%s) os(3..13) by the rule %s: X same: %s; b, os for r >= 19 same: %s' % (w, [T.os[r] for r in range(3, 15, 2)], X == base[w][2],
          all((T.b[r], T.os[r]) == (base[w][0].b[r], base[w][0].os[r]) for r in range(19, 200, 2))))
print('== other starts (b and os by the rules from the first size on) ==')
for w in ('star', 'circ'):
    for first in (16, 14, 12, 10, 8):
        T, out = tb3.build(w, first=first); X, lost, mx = summ(out)
        print('(%s) from %d: lost %s largest share %s' % (w, first, lost, mx))
print('== the lightest forms tried ==')
for first in (12, 10, 8, 6):
    T, out = tb3.build('star', first=first, np_low=lowS, nu_low=nuU, os_given=False); X, lost, mx = summ(out)
    print('(I*) from %d, NP*(10..24), U(5..23), no os given: lost %s largest share %s' % (first, lost, mx))
for first in (12, 10):
    T, out = tb3.build('circ', first=first, nu_low=nuU, os_given=False); X, lost, mx = summ(out)
    print('(I°) from %d, T24\'s NP(10..24), U(5..23), no os given: lost %s largest share %s' % (first, lost, mx))
