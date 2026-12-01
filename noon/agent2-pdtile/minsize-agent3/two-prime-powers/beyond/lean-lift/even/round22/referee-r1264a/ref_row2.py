"""Referee, second look: multisets of the row counted from the definition and held against the forms after the reports
(|S'| <= 2760, the row at most 130618 outside F_0, |III°| <= 18672, |N'(B)| <= 8206): the second referee's multiset reduced
to Z_8505 (the planner's multiset by the text's word), then a short climb on the number of bad signings by moves of one pair."""
import sys, time, random
import ref_lib as L
import ref_pairs as RP
import ref_22 as R22

BASE = [61779, 156425, 173229, 211045, 235503, 310730, 338215, 417852, 428076, 464526, 465385]


def ev(vals, n, label):
    B = [x for x in vals for _ in (0, 1)]
    r = R22.analyse(B, n, label)
    if r['Sp'] > 2760 or r['out'] > 130618 or r['IIIo'] > 18672 or r['Np'] > 8206 or r['bad'] > 836930:
        print('FAILURE OF A FORM AFTER THE REPORTS: see the line above', flush=True)
    return r


def main():
    secs = float(sys.argv[1])
    n = 8505
    vals = [x % n for x in BASE]
    cur = ev(vals, n, 'the second referee\'s multiset reduced modulo 8505:')
    rng = random.Random(22)
    t0 = time.time()
    k = 0
    best = dict(cur)
    while time.time() - t0 < secs:
        v2 = list(vals)
        i = rng.randrange(11)
        r = rng.random()
        x = v2[i]
        if r < 0.4:
            x = RP.crt(x % 1701, 1701, rng.randrange(5), 5)          # a new residue modulo 5
        elif r < 0.7:
            x = RP.crt(x % 1215, 1215, rng.randrange(7), 7)          # a new residue modulo 7
        else:
            lv = rng.randrange(1, 5)                                 # one 3-adic digit above the first (the first split is held)
            xr = x % 243
            dg = (xr // 3 ** lv) % 3
            y = xr + (rng.randrange(3) - dg) * 3 ** lv
            x = RP.crt(y % 243, 243, x % 35, 35)
        v2[i] = x
        new = ev(v2, n, '#%d' % k)
        k += 1
        for key in ('bad', 'IIIo', 'Sp', 'Np', 'SpNp'):
            best[key] = max(best[key], new[key])
        if new['bad'] >= cur['bad']:
            vals, cur = v2, new
    print('multisets of the row counted in the climb: %d; largest values met: bad %d, III° %d, S\' %d, N\' %d, S\' u N\' %d; the climb ended at %d bad signings'
          % (k, best['bad'], best['IIIo'], best['Sp'], best['Np'], best['SpNp'], cur['bad']))


if __name__ == '__main__':
    main()
