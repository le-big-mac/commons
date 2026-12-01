# Referee's own test on multisets of twenty-two elements with first split (8,8,6):
# |III \ F_0| counted from the definition over all 4194304 signings at every divisor (whole22.count_whole),
# held against 16192, against Remark L (15040 / 11200 by v_3(n) - j_0), against the number of triples of class
# parts (Lemma T as an equality) and against the lemma's count of triples; the total against 836930.
import sys, time, random
from collections import Counter
import whole22
from whole22 import count_whole, v3
import exactdef
from reftrip import profile, triple_count, gen_class, check_class, new_stats

_cache = {}


def rows_cached(d, residues):
    if d <= 1300:
        R = exactdef.powers_mod_phi(d)
        return {r: R[r] for r in set(residues)}
    return _orig(d, residues)


_orig = whole22.rows_mod_phi
whole22.rows_mod_phi = rows_cached

MODS = [(3, ()), (4, ()), (5, ()), (2, (5,)), (3, (5,)), (4, (5,)), (2, (7,)), (3, (7,)), (4, (7,)), (2, (5, 7)),
        (3, (5, 7)), (2, (25,)), (3, (25,)), (4, ()), (4, (5,)), (4, (7,))]


def triples_from_parts(ps, j0):
    """triples of signings of the classes, bad at one common divisor d with v_3(d) > j0, total sum not 0"""
    grp = []
    for p in ps:
        mask = 0
        for i, d in enumerate(p.divs):
            if v3(d) > j0:
                mask |= (1 << i)
        c = Counter()
        for x in range(1 << p.m):
            s = p.sig[x] & mask
            if s:
                c[(s, int(p.sums[x]))] += 1
        grp.append(c)
    tot = 0
    for (s1, a1), c1 in grp[0].items():
        for (s2, a2), c2 in grp[1].items():
            if not (s1 & s2):
                continue
            for (s3, a3), c3 in grp[2].items():
                if (s1 & s2 & s3) and a1 + a2 + a3 != 0:
                    tot += c1 * c2 * c3
    return tot


def main():
    seed = int(sys.argv[1])
    secs = float(sys.argv[2])
    rng = random.Random(seed)
    t0 = time.time()
    stats = new_stats()
    nms = 0
    best_iii = Counter()
    best_tot = 0
    arg_tot = None
    byexp = Counter()
    n16192 = [0]
    while time.time() - t0 < secs:
        k, qs = rng.choice(MODS)
        n = 3 ** k
        for q in qs:
            n *= q
        j0 = 1 if (k <= 2 or rng.random() < 0.8) else 2
        kk = k - j0
        n2 = n // 3 ** j0
        mult = n2 // 3 ** kk if kk > 0 else n2
        cls = []
        r = rng.random()
        if kk >= 1 and r < 0.45:
            # near the extremal shape: (4,2,2), (4,2,2), (2,2,2) at chosen levels, a few elements moved
            for base in ([0, 0, 0, 0, 1, 1, 2, 2], [0, 0, 0, 0, 1, 1, 2, 2], [0, 0, 1, 1, 2, 2]):
                lv = rng.randrange(1, kk + 1)
                el = [(mult * x * 3 ** (lv - 1) + rng.randrange(n2) * 0) % n2 for x in base]
                if qs and rng.random() < 0.5:
                    # give pairs residues modulo the other primes, keeping equal elements equal
                    step = 3 ** kk
                    mp = {}
                    for x in set(el):
                        mp[x] = (x + step * rng.randrange(mult)) % n2
                    el = [mp[x] for x in el]
                for _ in range(rng.choice([0, 0, 1, 2])):
                    el[rng.randrange(len(el))] = rng.randrange(n2)
                cls.append(el)
        else:
            for m in (8, 8, 6):
                cls.append(gen_class(m, kk, qs, rng) if kk >= 1 else [rng.randrange(n2) for _ in range(m)])
        order = [0, 1, 2]
        rng.shuffle(order)
        parts = []
        for res, c in zip(order, cls):
            parts.append([(3 ** (j0 - 1) * res + 3 ** j0 * x) % n for x in c])
        B = parts[0] + parts[1] + parts[2]
        r = count_whole(sorted(B), n)
        assert r['split'] == (8, 8, 6) and r['j0'] == j0, (B, n, r['split'], r['j0'])
        assert r['f0'] == 705432
        ps = [profile(p, n) for p in parts]
        for p in ps:
            check_class(p, stats)
        t_parts = triples_from_parts(ps, j0)
        t_lemma = triple_count(*ps)
        assert r['iii_out'] == t_parts, ("III minus F_0 is not the number of triples of parts", B, n, r['iii_out'], t_parts)
        assert r['iii_out'] <= t_lemma <= 16192, ("LEMMA III886 FAILS", B, n, r['iii_out'], t_lemma)
        # the referee's R2 for the row: 16192, or at most 16096; and with 16192 the lemma's count is 16192
        assert r['iii_out'] == 16192 or r['iii_out'] <= 16096, ("R2 for the row fails", B, n, r['iii_out'])
        assert t_lemma == 16192 or t_lemma <= 16096, ("R2 fails", B, n, t_lemma)
        if t_lemma == 16192:
            assert r['iii_out'] == 16192, ("16192 triples but fewer signings", B, n, r['iii_out'])
            n16192[0] += 1
        ex = k - j0
        if ex <= 1:
            assert r['iii_out'] <= 11200, ("Remark L, one exponent", B, n)
        if ex <= 2:
            assert r['iii_out'] <= 15040, ("Remark L, two exponents", B, n)
        if r['total'] > 836930:
            print("MORE THAN 836930:", r['total'], n, sorted(B), flush=True)
        byexp[min(ex, 3)] += 1
        best_iii[min(ex, 3)] = max(best_iii[min(ex, 3)], r['iii_out'])
        if r['total'] > best_tot:
            best_tot, arg_tot = r['total'], (n, sorted(B))
        nms += 1
    print("seed", seed, "seconds %.0f" % (time.time() - t0), "multisets of twenty-two elements with first split (8,8,6):", nms)
    print("by v_3(n) - j_0 (3 means 3 or more):", dict(sorted(byexp.items())))
    print("largest |III minus F_0| by v_3(n) - j_0:", dict(sorted(best_iii.items())))
    print("largest number of bad signings:", best_tot, "at", arg_tot)
    print("multisets with |III minus F_0| = 16192:", n16192[0], "(asserted for every multiset: 16192 or at most 16096)")
    print("ALL ASSERTIONS HELD")


if __name__ == '__main__':
    main()
