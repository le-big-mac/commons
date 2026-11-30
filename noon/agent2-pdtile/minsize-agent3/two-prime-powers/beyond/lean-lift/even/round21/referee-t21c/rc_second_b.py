# Referee, second look, part B.  usage: rc_second_b.py SEED SECONDS PART
# PART t2 : systems for Proposition T2 (the four families and the case of two outside classes at 19): exact count = formula
# PART l21: Remark L21' (a): further levels of 7 with any cofactor prime to 21 (moduli 7^3 * 5^a * 11 (* 13) (* 3))
# PART c21: where T21 and O21 meet: heavy at 5 with ((13,3,1^5); 0) at 7: |N_7(B)|, |N'(D)|, |N_7(D)| against O21's Lemma C21
import sys, time, random
import numpy as np
import rc_count as C
import rc_tables as T
import rc_test as R
import rc_press as P

M = 21
seed, secs, part = int(sys.argv[1]), float(sys.argv[2]), sys.argv[3]
rng = random.Random(seed)
t0 = time.time()
fails = 0


def total(B, fac):
    cn = C.Counter(B, fac)
    return 2 * len(cn.union(C.divisors(fac)))


if part == "t2":
    allx = list(range(M))
    S3, S5, S7 = [0, 1], [2, 3, 4, 5], [6, 7, 8, 9, 10, 11]
    seen = {}
    while time.time() - t0 < secs:
        v17 = rng.choice(['top', 'top', '33'])
        v19 = rng.choice(['top', 'top', 'out1', 'out1', 'out2'])
        fac = {3: 1, 5: 1, 7: 1, 11: 1, 13: 1, 17: 1, 19: 1}
        pool = list(range(6, 21))
        Y = rng.sample(pool, 5)
        j = rng.choice([0, 0, 1, 1, 2, 3])
        Z = rng.sample(Y, j) + rng.sample([x for x in pool if x not in Y], 3 - j)
        resd = {}
        for p, S in ((3, S3), (5, S5), (7, S7)):
            resd[p] = P.res_from(p, [[i for i in allx if i not in S]] + [[i] for i in S], rng)
        T11 = S3 + S5 + Y
        T13 = S3 + S5 + Z
        resd[11] = P.res_from(11, [T11] + [[i] for i in allx if i not in T11], rng)
        resd[13] = P.res_from(13, [T13] + [[i] for i in allx if i not in T13], rng)
        if v17 == 'top':
            T17 = rng.sample(allx, 5)
            resd[17] = P.res_from(17, [T17] + [[i] for i in allx if i not in T17], rng)
        else:
            six = rng.sample(allx, 6)
            resd[17] = P.res_from(17, [six[:3], six[3:]] + [[i] for i in allx if i not in six], rng)
        if v19 == 'top':
            h = rng.choice([0, 0, 1, 1, 2, 3])
            T19 = rng.sample(Y, h) + rng.sample([x for x in allx if x not in Y], 3 - h)
            resd[19] = P.res_from(19, [T19] + [[i] for i in allx if i not in T19], rng)
            k = h
        else:
            fac[19] = 2
            k = rng.choice([0, 0, 1, 2])
            uu = rng.sample(Y, k) + rng.sample([x for x in allx if x not in Y], 2 - k)
            c0, c1 = rng.sample(range(19), 2)
            digs = rng.sample(range(19), 19)
            res = {}
            others = [i for i in allx if i not in uu]
            for i, dg in zip(others, digs):
                res[i] = c0 + 19 * dg
            d1, d2 = rng.sample(range(19), 2)
            res[uu[0]] = c1 + 19 * d1
            res[uu[1]] = c1 + 19 * (d1 if v19 == 'out1' else d2)
            resd[19] = res
        B = R.crt(resd, fac)
        got = total(B, fac)
        jj = j * (j + 1)
        if (v17, v19) == ('top', 'top'):
            want = 248462 - jj - 2 * k
        elif (v17, v19) == ('33', 'top'):
            want = 248460 - jj - 2 * k
        elif (v17, v19) == ('top', 'out1'):
            want = 248460 - jj - 2 * k
        elif (v17, v19) == ('top', 'out2'):
            want = 248456 - jj
        else:
            want = None   # both structures lowered: not in Proposition T2 (K21's T3 would say 248458 - jj - 2k, or 248454 - jj)
        key = (v17, v19)
        seen.setdefault(key, []).append((j, k, got))
        if want is not None and got != want:
            fails += 1
            print("FAILURE", key, j, k, got, want, B, fac, flush=True)
        if got > 248462:
            fails += 1
            print("REFUTATION", got, B, fac, flush=True)
        # the families: 248460 exactly in (a), (b), (c), (d)
        infam = (key == ('top', 'top') and (j, k) in ((1, 0), (0, 1))) or (key == ('33', 'top') and (j, k) == (0, 0)) or (key == ('top', 'out1') and (j, k) == (0, 0))
        if (got == 248460) != infam:
            fails += 1
            print("FAILURE of the list", key, j, k, got, flush=True)
    print("seed", seed, "; seconds %.0f" % (time.time() - t0), "; systems:", sum(len(v) for v in seen.values()), "; failures:", fails)
    for key in sorted(seen):
        v = seen[key]
        print("  ", key, ":", len(v), "systems; (j, h or k) met:", sorted(set((a, b) for a, b, _ in v)), "; counts met:", sorted(set(c for _, _, c in v), reverse=True)[:8])
    both = seen.get(('33', 'out1'), []) + seen.get(('33', 'out2'), [])
    print("   both structures lowered (not in Proposition T2), (j, k, count):", sorted(set(both))[:12])

elif part == "l21":
    n_done = n_with = n_wider = 0
    best = {}
    while time.time() - t0 < secs:
        B, fac = R.make('second7', rng)
        n = C.dval(fac)
        extra = [11] + ([13] if rng.random() < 0.4 else [])
        for q in extra:
            mode = rng.choice(['same', 'two', 'pairs', 'rand'])
            if mode == 'same':
                r = [0] * M
            elif mode == 'two':
                r = [rng.randrange(2) for _ in range(M)]
            elif mode == 'pairs':
                srt = sorted(range(M), key=lambda i: B[i] % 343)
                r = [0] * M
                for pos, i in enumerate(srt):
                    r[i] = (pos // 2) % q if rng.random() < 0.9 else rng.randrange(q)
            else:
                r = [rng.randrange(q) for _ in range(M)]
            inv = pow(n, -1, q)
            B = [b + n * (((r[i] - b) * inv) % q) for i, b in enumerate(B)]
            n *= q
            fac[q] = 1
        cn = C.Counter(B, fac)
        live = C.live_levels(B, 7, fac[7])
        if not live:
            continue
        l = live[0]
        g = C.level_groups(B, 7, l)
        fulls = [R.sizes_of(x) for x in g.values() if len(x) == 7]
        struct = (fulls[0], M - sum(fulls[0])) if len(fulls) == 1 else None
        ds = [d for d in C.divisors(fac) if 3 not in d and d.get(7, 0) > l and d[7] in live]
        wide = cn.union(ds)
        narrow = cn.union([d for d in ds if all(p in (5, 7) for p in d)])
        contributing = sum(1 for lp in live[1:] if len(cn.union([d for d in ds if d[7] == lp])))
        n_done += 1
        if len(wide):
            n_with += 1
            if len(wide) > len(narrow):
                n_wider += 1
            if struct not in T.L21 or 2 * len(wide) > T.L21[struct] or contributing > 1:
                fails += 1
                print("FAILURE", struct, 2 * len(wide), contributing, B, fac, flush=True)
            else:
                best[struct] = max(best.get(struct, 0), 2 * len(wide))
    print("seed", seed, "; seconds %.0f" % (time.time() - t0), "; multisets:", n_done, "; with signings at a further level (any cofactor prime to 21):", n_with,
          "; of them with more signings than at the cofactors 5^k:", n_wider, "; failures:", fails)
    print("   largest met by structure:", best)

elif part == "c21":
    n_done = n_hit = 0
    mxv = {'N7': 0, 'NpD': 0, 'N7D': 0, 'count': 0}
    mn7 = None
    while time.time() - t0 < secs:
        B, fac, kind = P.make(rng)
        R.check(B, fac, 'c21')
        n_done += 1
        L = R.LAST
        if L.get('split') == (19, 1, 1) and L.get('heavy5') and L.get('struct7') == ((13, 3, 1, 1, 1, 1, 1), 0):
            n_hit += 1
            for kk in mxv:
                mxv[kk] = max(mxv[kk], L[kk])
            mn7 = L['N7'] if mn7 is None else min(mn7, L['N7'])
            if L['N7'] != 10296 or L['NpD'] > 876 or L['N7D'] > 756 or L['count'] > 245760:
                fails += 1
                print("DIFFERS from O21's Lemma C21 or Theorem O:", L, B, fac, flush=True)
    print("seed", seed, "; seconds %.0f" % (time.time() - t0), "; multisets:", n_done, "; heavy at 5 with ((13,3,1^5); 0) at 7:", n_hit,
          "; failures of my own checks:", len(R.FAILS), "; differences from O21's Lemma C21 (N_7(B) = 10296, |N'(D)| <= 876, |N_7(D)| <= 756, count <= 245760):", fails)
    print("   largest met:", mxv, "; least |N_7(B)| met:", mn7)
