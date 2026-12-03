# Kinds K1 and K2: one full group at the prime 5.
#  K1: every list of five positive sizes on Z_5 (exact: five equal sums other than 0).
#  K2: Z_25: every list of five even sizes; each class flat (one subclass) or split into five even subclass sizes
#      (all splits; if a list has more than CAP combinations, each class keeps flat + its 8 most uneven + 8 most even splits).
# usage: python -B s_lists.py m [m ...]
import sys, json, itertools, time
import nlib

CAP = 6000


def parts_exact(total, k, maxpart=None):
    """partitions of total into exactly k positive parts, non-increasing"""
    if maxpart is None:
        maxpart = total
    if k == 0:
        if total == 0:
            yield ()
        return
    if total < k or total > k * maxpart:
        return
    for first in range(min(maxpart, total - k + 1), 0, -1):
        for rest in parts_exact(total - first, k - 1, first):
            yield (first,) + rest


def main():
    out = open('results.jsonl', 'a')
    for m in [int(a) for a in sys.argv[1:]]:
        t0 = time.time()
        best = (-1, None)
        n1 = 0
        for lst in parts_exact(m, 5):
            c = nlib.count_prime(5, list(lst))
            n1 += 1
            if c > best[0]:
                best = (c, lst)
        print('m=%d K1 (Z_5, all lists of five positive sizes): %d lists counted, best %d at %s' % (m, n1, best[0], best[1]), flush=True)
        out.write(json.dumps(dict(kind='K1 lists at 5', m=m, n=5, res=list(range(5)), mult=list(best[1]), count=best[0], counted=n1)) + '\n')
        # K2
        best2 = (-1, None)
        n2 = 0
        trimmed = 0
        for half in parts_exact(m // 2, 5):
            sizes = [2 * h for h in half]
            opts = []
            for s in sizes:
                o = [(s, 0, 0, 0, 0)]
                if s >= 10:
                    o += [tuple(2 * x for x in q) for q in parts_exact(s // 2, 5)]
                opts.append(o)
            tot = 1
            for o in opts:
                tot *= len(o)
            if tot > CAP:
                trimmed += 1
                opts = [o if len(o) <= 17 else [o[0]] + o[1:9] + o[-8:] for o in opts]
            for combo in itertools.product(*opts):
                mu = [list(c) for c in combo]
                c = nlib.count_p2(5, mu)
                n2 += 1
                if c > best2[0]:
                    best2 = (c, mu)
        mu = best2[1]
        res = [c + 5 * k for c in range(5) for k in range(5) if mu[c][k]]
        mult = [mu[c][k] for c in range(5) for k in range(5) if mu[c][k]]
        print('m=%d K2 (Z_25, lists with splits at the second level): %d multisets counted (%d lists trimmed), best %d at %s  [%.1f s]' % (
            m, n2, trimmed, best2[0], mu, time.time() - t0), flush=True)
        out.write(json.dumps(dict(kind='K2 two levels of 5', m=m, n=25, res=res, mult=mult, count=best2[0], counted=n2)) + '\n')
    out.close()


if __name__ == '__main__':
    main()
