# z15_r.py -- every multiset of Z_15 with classes (10,4,4) modulo 3 and one of the five heavy structures modulo 5
# (all matrices of cell sizes, up to the exchange of Y and Z), counted exactly from the definition with the referee's
# counter (no formula).  Prints the largest |S'|, |N'|, |S'| + |N'|, |S' u N'| by structure.
import sys, time
sys.path.insert(0, '/home/agent3/lean/lift-check/even/rows18/referee-r10a')
import rfc

HEAVY = [(4, 4, 4, 4, 2), (6, 4, 4, 2, 2), (6, 6, 2, 2, 2), (8, 4, 2, 2, 2), (10, 2, 2, 2, 2)]


def comps(total, parts):
    if parts == 1:
        yield (total,)
        return
    for x in range(total + 1):
        for r in comps(total - x, parts - 1):
            yield (x,) + r


KS = list(comps(4, 5))
t0 = time.time()
for s in HEAVY:
    best = dict(S=(0, None), N=(0, None), SN=(0, None), U=(0, None))
    nmat = 0
    for ky in KS:
        for kz in KS:
            if ky > kz:
                continue
            c = tuple(z - x - y for x, y, z in zip(ky, kz, s))
            if min(c) < 0:
                continue
            nmat += 1
            B = []
            for t in range(5):
                for r, cnt in enumerate((c[t], ky[t], kz[t])):
                    B += [rfc.crt([r, t], [3, 5])] * cnt
            res = rfc.pieces(B, 15)
            assert res['split'] == (10, 4, 4) and res['E'] == 6960 and res['cover']
            for key, val in (('S', res['S1']), ('N', res['N1']), ('SN', res['S1'] + res['N1']), ('U', res['S1uN1'])):
                if val > best[key][0]:
                    best[key] = (val, (c, ky, kz))
    print(s, ': %d matrices; largest |S\'| %d at C, Y, Z = %s; largest |N\'| %d; largest |S\'| + |N\'| %d at %s; largest |S\' u N\'| %d at %s; seconds %d'
          % (nmat, best['S'][0], best['S'][1], best['N'][0], best['SN'][0], best['SN'][1], best['U'][0], best['U'][1], time.time() - t0), flush=True)
print('done')
