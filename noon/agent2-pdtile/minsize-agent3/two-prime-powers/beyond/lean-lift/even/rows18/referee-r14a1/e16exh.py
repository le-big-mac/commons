# Referee: Fact E16 by exhaustion over class sizes (Z_7, Z_11, Z_13, Z_49), a family on Z_77, and (D7).
# usage: e16exh.py PART SECONDS
import sys, time, random, itertools
from collections import Counter as Cnt
import numpy as np
from cyc16 import Counter, factor, divisors, live_levels

PART = sys.argv[1]
SECS = float(sys.argv[2])
t0 = time.time()


def partitions(n, maxparts, maxpart=None):
    if maxpart is None:
        maxpart = n
    if n == 0:
        yield ()
        return
    if maxparts == 0:
        return
    for first in range(min(n, maxpart), 0, -1):
        for rest in partitions(n - first, maxparts - 1, first):
            yield (first,) + rest


def outside(C, A):
    bad = C.bad(A).reshape(len(C.divs), -1)
    sig = C.sig.ravel()
    m = bad.any(0) & (sig != 0)
    return bad, sig, m


if PART == 'prime':
    for p in (7, 11, 13):
        C = Counter(p, 16, seed=p)
        res = Cnt()
        n = 0
        best = []
        for lam in partitions(16, p):
            A = []
            for i, s in enumerate(lam):
                A += [i] * s
            bad, sig, m = outside(C, A)
            n += 1
            c = 2 * int(m.sum())
            res[c] += 1
            if c:
                sums = sorted(set(abs(int(x)) for x in sig[m]))
                best.append((c, lam, sums))
        print('Z_%d: all %d lists of class sizes of sixteen elements; number of signings outside sum 0 bad at %d '
              '(value: lists): %s' % (p, n, p, sorted(res.items())))
        for b in sorted(best, reverse=True):
            print('    ', b)
    print('seconds', int(time.time() - t0))

if PART == 'z49':
    C = Counter(49, 16, seed=49)
    res = Cnt()
    res7 = Cnt()
    res49 = Cnt()
    n = 0
    top = []
    sumsall = Cnt()
    done = True
    subs = {s: list(partitions(s, 7)) for s in range(1, 17)}
    for lam in partitions(16, 7):
        # for equal parts take the sub-partitions in non-increasing order of index (structures up to order)
        groups = []
        for s, grp in itertools.groupby(lam):
            k = len(list(grp))
            groups.append(list(itertools.combinations_with_replacement(range(len(subs[s])), k)))
        sizes = [s for s, grp in itertools.groupby(lam) for _ in grp]
        for choice in itertools.product(*groups):
            flat = [c for g in choice for c in g]
            A = []
            struct = []
            for i, (s, c) in enumerate(zip(sizes, flat)):
                sub = subs[s][c]
                struct.append(sub)
                for j, t in enumerate(sub):
                    A += [i + 7 * j] * t
            bad, sig, m = outside(C, A)
            n += 1
            c = 2 * int(m.sum())
            res[c] += 1
            if c:
                k7 = C.divs.index(7)
                k49 = C.divs.index(49)
                res7[2 * int((bad[k7] & m).sum())] += 1
                res49[2 * int((bad[k49] & m).sum())] += 1
                for x in sig[m]:
                    sumsall[abs(int(x))] += 1
                if (bad[k7] & bad[k49] & m).any():
                    print('  a signing outside sum 0 bad at 7 and at 49:', struct)
                # which level: must be the first live level
                lv = live_levels(A, 7, 2)
                if (bad[k49] & m).any() and lv[0] != 2:
                    print('  FAIL: bad at 49 outside sum 0 with a live level 1:', struct)
                if (bad[k7] & m).any() and lv[0] != 1:
                    print('  FAIL: bad at 7 outside sum 0, level 1 not live?', struct)
                top.append((c, tuple(struct)))
            if c > 8:
                print('  FAIL: more than 8:', c, struct)
            if time.time() - t0 > SECS:
                done = False
                break
        if not done:
            break
    print('Z_49: %d structures (class sizes modulo 7, each class by its sizes modulo 49)%s; number of signings outside '
          'sum 0 bad at 7 or 49 (value: structures): %s' % (n, '' if done else ' (STOPPED BY THE CLOCK, not all)',
                                                           sorted(res.items())))
    print('   bad at 7 (value: structures with a signing outside sum 0):', sorted(res7.items()))
    print('   bad at 49 (value: structures with a signing outside sum 0):', sorted(res49.items()))
    print('   absolute sums of these signings (half counts):', sorted(sumsall.items()))
    print("   structures with a signing outside sum 0:", len(top))
    for c, s in sorted(top, reverse=True)[:40]:
        print('      ', c, s)
    print('seconds', int(time.time() - t0))

if PART == 'z77':
    # (6,1^10) at 11; the ten single elements take at most two residues modulo 7 (0 and b, k of them 0); the six any
    C = Counter(77, 16, seed=77)
    res = Cnt()
    kinds = Cnt()
    n = 0
    done = True
    k7 = C.divs.index(7)
    k11 = C.divs.index(11)
    k77 = C.divs.index(77)
    for six in itertools.combinations_with_replacement(range(7), 6):
        for k in range(5, 11):
            for b in range(1, 7):
                if k == 10 and b > 1:
                    continue
                sing = [0] * k + [b] * (10 - k)
                A = [(11 * 0 + 0) for _ in range(0)]
                # element with residue r7 modulo 7 and r11 modulo 11: 22 r7 + 56 r11 mod 77 (22 = 1 mod 7, 0 mod 11; 56 = 0 mod 7, 1 mod 11)
                A = [(22 * r7) % 77 for r7 in six] + [(22 * r7 + 56 * (i + 1)) % 77 for i, r7 in enumerate(sing)]
                bad, sig, m = outside(C, A)
                n += 1
                c = 2 * int(m.sum())
                res[c] += 1
                if c:
                    c7 = 2 * int((bad[k7] & m).sum())
                    c77 = 2 * int((bad[k77] & ~bad[k7] & m).sum())
                    kinds[(c7, c77)] += 1
                    s7 = set(abs(int(x)) for x in sig[bad[k7] & m])
                    s77 = set(abs(int(x)) for x in sig[bad[k77] & ~bad[k7] & m])
                    if (bad[k11] & m).any() or not s7 <= {14} or not s77 <= {4} or c7 > 8 or c77 > 2 or c > 8:
                        print('  FAIL', A, c7, c77, s7, s77)
                if time.time() - t0 > SECS:
                    done = False
                    break
            if not done:
                break
        if not done:
            break
    print('Z_77, structure (6,1^10) at 11, the ten single elements on at most two residues modulo 7: %d multisets%s; '
          'signings outside sum 0 bad at 7, 11 or 77 (value: multisets): %s' % (
              n, '' if done else ' (STOPPED BY THE CLOCK)', sorted(res.items())))
    print('   (number bad at 7, number bad at 77 and not at 7): multisets:', sorted(kinds.items()))
    print('seconds', int(time.time() - t0))

if PART == 'd7':
    rng = random.Random(7)
    tot = Cnt()
    seven = 0
    fails = 0
    for n in (49, 77, 91, 143, 539, 1001, 343, 637):
        divs = [d for d in divisors(n) if d > 1]
        for r in range(1, 8):
            C = Counter(n, r, seed=n + r)
            sig = C.sig.ravel()
            cnt = 0
            tend = time.time() + SECS / (8 * 7)
            fac = factor(n)
            while time.time() < tend:
                # residues: few values for every digit, or (for r = 7) all different
                A = []
                dig = {}
                for p, a in fac.items():
                    for t in range(a):
                        kk = rng.choice([1, 1, 2, 2, 3, r, r])
                        vals = rng.sample(range(p), min(kk, p))
                        mode = rng.random()
                        if mode < 0.35 and r <= p:
                            dig[(p, t)] = rng.sample(range(p), r)
                        else:
                            dig[(p, t)] = [rng.choice(vals) for _ in range(r)]
                for i in range(r):
                    x = 0
                    mod = 1
                    for p, a in fac.items():
                        res = sum(dig[(p, t)][i] * p ** t for t in range(a))
                        q = p ** a
                        inv = pow(mod, -1, q)
                        x = x + mod * (((res - x) * inv) % q)
                        mod *= q
                    A.append(x % n)
                bad = C.bad(A).reshape(len(C.divs), -1)
                cnt += 1
                m = bad.any(0) & (sig != 0)
                tot[(n, r, 'multisets')] += 1
                if m.any():
                    tot[(n, r, 'with a bad signing of sum not 0')] += 1
                    ok = (r == 7) and (np.abs(sig[m]) == 7).all()
                    if ok:
                        # one full group (1^7) at a level j of 7 with 7^j | d for every d at which it is bad
                        for kd, d in enumerate(C.divs):
                            if (bad[kd] & m).any():
                                found = False
                                j = 1
                                while d % 7 ** j == 0:
                                    if len(set(b % 7 ** (j - 1) for b in A)) == 1 and len(set(b % 7 ** j for b in A)) == 7:
                                        found = True
                                    j += 1
                                ok = ok and found
                    if not ok:
                        fails += 1
                        print('  FAIL (D7)', n, r, A)
                    else:
                        seven += 1
    print('(D7): multisets of r <= 7 elements on Z_49, 77, 91, 143, 539, 1001, 343, 637, all signings, all divisors > 1:')
    byr = Cnt()
    byr2 = Cnt()
    for (n, r, w), c in tot.items():
        if w == 'multisets':
            byr[r] += c
        else:
            byr2[r] += c
    print('   multisets by r:', sorted(byr.items()))
    print('   multisets with a bad signing of sum not 0, by r:', sorted(byr2.items()), '; failures:', fails)
    print('seconds', int(time.time() - t0))
