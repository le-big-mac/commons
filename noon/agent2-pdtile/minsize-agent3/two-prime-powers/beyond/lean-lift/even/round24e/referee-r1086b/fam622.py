# Referee, second look: the evaluation of the frame for the one family that carries Lemma III1086 (X of 3-split (6,2,2),
# Y of kind (Y1): eight signings of O(Y) on one level a_Y >= j_Y), from the numbers in the text's proof of Lemma III1086,
# over all values of the levels 1..7 (and "no such level"), with and without clause (once).
import itertools
L = 7; NONE = 99
def run(npr, once):
    best = (-1,); vals = {}
    lev = range(1, L + 1)
    for jX in lev:
        for j6, v6, o6 in [(a, b, 1) for a in lev for b in lev if jX < a <= b] + [(a, NONE, 0) for a in lev if a > jX] + [(NONE, NONE, 0)]:
            def al(v):
                if v < jX: return 252 + npr
                if v == jX: return 110
                if v < j6: return 80
                if o6: return 40 if v == v6 else 32
                return 48
            for jY in lev:
                for aY in lev:
                    if aY < jY: continue
                    zb = lambda w: 70 if w < aY else 24
                    for vZ in list(lev) + [NONE]:
                        oz = vZ != NONE
                        zeta = lambda w: 8 if (oz and w >= vZ) else 20
                        TA = 8 * al(aY) * (zeta(aY) + (2 if oz and aY == vZ else 0))
                        TB = 2 * al(vZ) * zb(vZ) if oz else 0
                        TC = 30 * zb(jX) * zeta(jX) + (8 * zb(v6) * zeta(v6) if o6 else 0)
                        t2 = npr * 8 * zb(vZ) if (oz and vZ < jX) else 0
                        t3 = npr * 20 * 24 if jY < jX else 0
                        if once and oz and jY <= vZ < jX: t2 = 0
                        v = TA + TB + TC + t2 + t3
                        vals[v] = vals.get(v, 0) + 1
                        if v > best[0]: best = (v, dict(jX=jX, j6=j6, v6=v6, o6=o6, jY=jY, aY=aY, vZ=vZ, TA=TA, TB=TB, TC=TC, t2=t2, t3=t3))
    top = sorted(vals, reverse=True)[:4]
    print("n' = %d, clause (once) %s: configurations %d; the largest values %s; the largest at %s" % (npr, 'on' if once else 'off', sum(vals.values()), top, best[1]))
    return best[0]
a = run(0, False); b = run(2, False); c = run(0, True); d = run(2, True)
assert (a, b, c, d) == (60176, 61472, 60176, 61376), (a, b, c, d)
print('ASSERTED: 60176 and 61472 without the clause, 60176 and 61376 with it, for this family')
