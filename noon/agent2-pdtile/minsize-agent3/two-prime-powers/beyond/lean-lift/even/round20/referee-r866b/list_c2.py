# Referee's own (unrefereed) finer counts: the largest number of signings of N'(X u Y) with a given part on X (a) and with
# a given part on Y (b), from the class vectors, when X u Y is one full group (4,4,2,2,2) or (6,2,2,2,2) at a level of 5:
# N'(X u Y) = {five equal class sums 2u} and at most the two constant signings.
import itertools, json
from math import comb
from list_c import p, A_LIST, N5, NBH, NB, FF, FC, triples, canon


def max_restr(kFix, kFree):
    """largest number of signings eta of the union with five equal class sums +-2 (plus one if the part is constant: a
    constant signing) that have one given part on the class with vector kFix; the other class has the vector kFree"""
    best = 0
    ranges = [range(-k, k + 1, 2) for k in kFix]
    for t in itertools.product(*ranges):
        tot = 0
        for u in (1, -1):
            prod = 1
            for c in range(5):
                prod *= p(kFree[c], 2 * u - t[c])
            tot += prod
        const = all(abs(t[c]) == kFix[c] for c in range(5)) and len(set(1 if t[c] > 0 else -1 for c in range(5) if kFix[c] > 0)) == 1
        best = max(best, tot + (1 if const else 0))
    return best


if __name__ == '__main__':
    # (1) exactly one large: X u Y large, X u Z not large (n_XZ <= 22), n_YZ <= 8
    print('exactly one large: for every k_X below an order a of the two lists (eight elements):')
    worst = {}
    for a in A_LIST:
        sa = tuple(sorted(a, reverse=True))
        for kX in itertools.product(*[range(x + 1) for x in a]):
            if sum(kX) != 8:
                continue
            kY = tuple(x - y for x, y in zip(a, kX))
            am = max_restr(kX, kY)
            bm = max_restr(kY, kX)
            nXY = N5[sa] + 2
            val = 22 * am + min(4 * nXY, 8 * bm) + 88
            w = worst.setdefault(sa, dict(val=0, amax=0, bmax=0))
            w['amax'] = max(w['amax'], am); w['bmax'] = max(w['bmax'], bm)
            if val > w['val']:
                w['val'] = val; w['arg'] = (kX, kY, am, bm)
    for sa, w in worst.items():
        print('  ', sa, 'largest count on X:', w['amax'], ' largest count on Y:', w['bmax'], ' largest 22*a + min(4*n_XY, 8*b) + 88:', w['val'], 'at (k_X, k_Y, a, b) =', w['arg'])
    # (2) both large: the list again with T_Y <= min(4*n_XY, 8*b_Y), T_Z <= min(4*n_XZ, 8*b_Z)
    T = triples()
    cls = {}
    for kX, kY, kZ, a, a2 in T:
        cls.setdefault(canon(kX, kY, kZ), (kX, kY, kZ, a, a2))
    rows = []
    for key, (kX, kY, kZ, a, a2) in sorted(cls.items()):
        sa = tuple(sorted(a, reverse=True)); sa2 = tuple(sorted(a2, reverse=True))
        nXY = N5[sa] + 2; nXZ = N5[sa2] + 2
        tau = FF(kX, kY, kZ) + FC(kX, kY) + FC(kX, kZ) + 2
        bY = max_restr(kY, kX); bZ = max_restr(kZ, kX)
        old = tau + 4 * (nXY + nXZ)
        new = tau + min(4 * nXY, 8 * bY) + min(4 * nXZ, 8 * bZ)
        s = tuple(sorted((x + y + z for x, y, z in zip(kX, kY, kZ)), reverse=True))
        rows.append(dict(s=s, old=old, new=new, tau=tau, bY=bY, bZ=bZ, k=(kX, kY, kZ)))
    print('both large, 133 classes of triples: largest old bound', max(r['old'] for r in rows), ' largest finer bound', max(r['new'] for r in rows))
    print('largest finer bound + NB(s) (the text\'s NB):', max(r['new'] + NB(r['s']) for r in rows))
    heavy = set(NBH)
    print('largest finer bound over the vectors s that are not heavy:', max(r['new'] for r in rows if r['s'] not in heavy),
          ' -> with 2178 in place of 2076:', max(r['new'] for r in rows if r['s'] not in heavy) + 2178)
    print('for each heavy s: largest finer bound, 2658 minus it (what |N\'(B)| may be), and the number of Lemma N20 (b)')
    for s in sorted(heavy, reverse=True):
        m = max(r['new'] for r in rows if r['s'] == s)
        print('  ', s, m, 2658 - m, NBH[s], 'needs N20 (b)' if 2658 - m < 2178 else '2178 is enough')
    bys = {}
    for r in rows:
        d = bys.setdefault(r['s'], dict(new=0))
        if r['new'] > d['new']:
            d['new'] = r['new']; d['old'] = r['old']; d['k'] = r['k']; d['tau'] = r['tau']
    print('s | finer bound | old bound | tau | triple')
    for s, d in sorted(bys.items(), key=lambda kv: -kv[1]['new']):
        print('  ', s, d['new'], d['old'], d['tau'], d['k'])
