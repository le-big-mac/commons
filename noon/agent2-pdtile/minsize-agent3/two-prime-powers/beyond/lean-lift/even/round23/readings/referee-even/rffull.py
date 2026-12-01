# Referee: built multisets of each kind, counted exactly with the referee's own counter, and the least X over ALL patterns.
import sys, time
import numpy as np
import rfcount as rc
import rf23 as r

S3, S5, S7, Y0, K = r.S3, r.S5, r.S7, r.Y0, r.K
N, ALL = r.N, r.ALL

CASES = {
    # name: (Z, z, T19, Tab, with23, expected count)
    'x0': (K[:5], 7, [0, 2, 3, 4, 5], None, False, 947100),
    'x1': ([6] + K[:4], 13, [1, 7, 14, 20, 21], None, True, 947100),
    'x2': (K[:5], 12, [2, 12, 13, 21, 22], None, False, 947100),
    'x3': ([6] + K[:4], 6, [0, 2, 3, 4, 5], None, False, 947100),
    'x4': (K[:5], 20, [0, 12, 13, 14, 15], None, True, 947100),
    'w_j2': ([6, 7] + K[:3], 8, [0, 2, 13, 20, 21], None, False, 947098),
    'w_j2b': ([6, 7] + K[:3], 6, [0, 2, 3, 4, 5], None, True, 947098),
    'w_s3': (K[:5], 6, [0, 1, 2, 3, 4], None, False, 947098),
    'w_s3b': ([6] + K[:4], 13, [0, 1, 6, 13, 20], None, False, 947098),
    'w_h2': (K[:5], 7, [1, 2, 3, 6, 7], None, False, 947098),
    'w_h2b': ([6] + K[:4], 14, [2, 6, 12, 13, 14], None, True, 947098),
    'w_ab': (K[:5], 6, None, ([0, 1, 2], [3, 13, 14]), False, 947098),
    'w_ab2': (K[:5], 7, None, ([6, 7, 13], [2, 14, 15]), False, 947098),
    'w_ab3': ([6] + K[:4], 12, None, ([0, 12, 20], [3, 4, 5]), True, 947098),
    'w_ab4': (K[:5], 6, None, ([0, 1, 6], [2, 3, 4]), False, 947098),
    'v_ab_split': (K[:5], 6, None, ([0, 2, 13], [1, 3, 14]), False, 947096),
    'v_ab_yy': (K[:5], 6, None, ([6, 2, 13], [7, 3, 14]), False, 947096),
}


def reduce_family(sets):
    """drop every set that lies inside another set of the family (the union U_e (A_e n chi A_e) does not change)."""
    order = sorted(sets, key=lambda d: (-len(sets[d]), d))
    kept = []
    inds = {}
    dropped = {}
    for d in order:
        s = sets[d]
        host = None
        for e in kept:
            if inds[e][s].all():
                host = e
                break
        if host is None:
            kept.append(d)
            inds[d] = r.ind(s)
        else:
            dropped[d] = host
    return {d: sets[d] for d in kept}, dropped


def run(name, B, n, Z, z=None, T19=None, Tab=None, expected=None):
    t0 = time.time()
    sets = r.bad_sets(B, n, key=name)
    u = np.unique(np.concatenate(list(sets.values())))
    red, dropped = reduce_family(sets)
    print('%s: on Z_%d = %s: %d bad signings (expected %s); divisors with a bad signing: %d; after dropping the sets that lie inside another: %s; %.0f s' % (
        name, n, rc.factor(n), len(u), expected, len(sets), sorted((d, len(s)) for d, s in red.items()), time.time() - t0), flush=True)
    if dropped:
        print('%s: dropped (divisor: inside the set of): %s' % (name, sorted(dropped.items())[:40]), flush=True)
    assert expected is None or len(u) == expected
    X, A, lab = r.X_all(red)
    inner = np.ones(N, dtype=bool)
    inner[0] = inner[ALL] = False
    vals, cnts = np.unique(X[inner], return_counts=True)
    print('%s: X over the %d patterns that are not constant: least %d; least values (value, patterns): %s; so every lift has at most 2*%d - %d = %d; %.0f s' % (
        name, int(inner.sum()), int(vals[0]), list(zip(vals[:5].tolist(), cnts[:5].tolist())), len(u), int(vals[0]), 2 * len(u) - int(vals[0]), time.time() - t0), flush=True)
    return sets, red, X


if __name__ == '__main__':
    name = sys.argv[1]
    Z, z, T19, Tab, w23, expected = CASES[name]
    B, n = r.build(Z, z=z, T19=T19, Tab=Tab, with23=w23)
    print('%s: T_13 = S_3 + S_5 + %s; seventh of T_17: %s; T_19: %s; classes of three of 19: %s; with 23: %s' % (name, Z, z, T19, Tab, w23))
    print('%s: multiset %s' % (name, B), flush=True)
    sets, red, X = run(name, B, n, Z, z, T19, Tab, expected)
    # the formulas for the sets of 17 and 19 against the exact sets
    f17, f255 = r.f17_sets(z)
    ok17 = sorted(f17) == sets[17].tolist() and sorted(f255) == sets[255].tolist()
    f19 = r.f19_set(T19) if Tab is None else r.f19ab_set(*Tab)
    ok19 = sorted(f19) == sets[19].tolist()
    others = sorted(d for d in sets if (d % 17 == 0 or d % 19 == 0) and d not in (17, 19, 255))
    print('%s: the formula sets equal the exact sets at 17 and 255: %s; at 19: %s; other divisors with 17 or 19 that have a bad signing: %s' % (name, ok17, ok19, others), flush=True)
