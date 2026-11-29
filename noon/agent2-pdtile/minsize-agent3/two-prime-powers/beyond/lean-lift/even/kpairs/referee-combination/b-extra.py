"""Referee of the combination, part B, second run: more digits, the rows that pass by one route only, the count of rows
whose least kappa comes by route R (to compare with the count printed by the program of P3's referee), and the
0.247776.  Uses the definitions of b-table.py (its text up to the line 'ROUTES = {}' is executed)."""
import sys
src = open('/home/agent3/lean/lift-check/even/kpairs/referee-combination/b-table.py').read().split('\nROUTES = {}')[0]
exec(src)
K1B = Fr(247776, 10 ** 6)
for sarg in ['14671/1000000', '13622/1000000', '9809/1000000', '9281/1000000', '9271/1000000']:
    s = Fr(sarg); rows, info = build(s)
    others = {k: p for k, p in rows.items() if k != (2, 2)}
    theta = max(min(kR(p), p['P']) for p in others.values())
    A22 = s + Fr(1, 8) + T3S + KE2 / 4
    kl = max(KE2, theta, min(A22, kR(rows[(2, 2)])))
    kp = up12(kl)
    print('\ns = %s: least kappa to 24 places %s ; printed %s ; printed - least = %.3e' % (sarg, dec(kl, 24), dec(kp, 12), float(kp - kl)))
    nR = sum(1 for p in rows.values() if kR(p) <= p['P'])
    nRs = sum(1 for p in rows.values() if kR(p) < p['P'])
    print('  rows whose least kappa comes by route R (fixed point of R <= P): %d (strictly: %d) of %d' % (nR, nRs, len(rows)))
    onlyP = [(k, p) for k, p in others.items() if Rv(p, kp) > kp and p['P'] <= kp]
    onlyR = [(k, p) for k, p in others.items() if Rv(p, kp) <= kp and p['P'] > kp]
    print('  rows passing by P only at the printed kappa: %s' % [(k, 'P = %s' % nearest(p['P']), 'R = %s' % nearest(Rv(p, kp))) for k, p in onlyP])
    print('  rows passing by R only: %d ; of them with a size of 20 or more: %s' % (len(onlyR), [k for k, p in onlyR if (k[1] == '>240' or k[1] >= 20)]))
    big = [k for k, p in rows.items() if min(Rv(p, kp), p['P']) >= K1B]
    print('  rows with min(R(kappa), P) >= 0.247776 at the printed kappa: %d ; largest min(R, P) over ALL rows incl. (2,2): %s' % (len(big), nearest(max(min(Rv(p, kp), p['P']) for p in rows.values()))))
    margins = sorted(((kp - min(Rv(p, kp), p['P'])), k) for k, p in others.items())[:4]
    print('  smallest margins kappa - min(R(kappa), P) over the rows other than (2,2): %s' % [(str(k), '%.6e' % float(m)) for m, k in margins])
    print('  y*(10) = %s ; x*(n) least over n >= 10 to 240: %s' % (dec(min(s, xs(10)), 9), nearest(min(xs(n) for n in range(10, 241, 2)), 9)))
    # the Lemma D namings in the row (6, 10) by hand
    a = xs(6) * c(10) + xs(6) * xs(10) + hs(6) * xs(10) + (c(6) - hs(6)) * min(s, xs(10))
    b = xs(10) * c(6) + xs(10) * xs(6) + hs(10) * xs(6) + (c(10) - hs(10)) * 0
    print('  row (6,10): Lemma D with (s,e) = (6,10): %s = %s ; with (10,6): %s = %s ; product bound %s ; g = %s' % (a, dec(a, 12), b, dec(b, 12), xs(6) * c(10) + c(6) * xs(10) + xs(6) * xs(10), min(max(a, b), xs(6) * c(10) + c(6) * xs(10) + xs(6) * xs(10))))
