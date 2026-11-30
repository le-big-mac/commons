# Reader's own computation of the overlap of the bad set with its twist, for every parity pattern.
#
# B on Z_n', n' odd.  A lift of B to Z_2n' is fixed by the parities of the lifted elements: a pattern pi in {0,1}^m.
# The twist of a signing eps by pi changes the sign of the elements with pi = 1.  In the index of cnt18.py (bit k = 1
# exactly if element k has the sign -1) the twist is  index XOR pattern.
#   overlap(pi) = #{ eps bad modulo n' : twist of eps by pi is bad modulo n' }.
# DIRECT count: for every one of the 2^m patterns the bad indices are XORed with the pattern and looked up in the
# table of the bad set.  No transform.  (A transform of my own is run as a second road and held against it for all
# patterns.)
import sys, time, re, json
import numpy as np
import cnt18

NP = 2835
OTHERS = [
    ("search of T18's author", [81, 81, 353, 353, 650, 650, 730, 730, 901, 901, 1757, 1757, 1869, 1869, 1947, 1947, 2773, 2773]),
    ("not nine pairs", [558, 558, 646, 646, 1032, 1355, 1355, 1463, 1463, 1555, 1555, 1599, 1924, 1924, 2037, 2381, 2381, 2604]),
]


def placements(path):
    out = []
    for line in open(path):
        mm = re.match(r"placement (\d+) .*?: (\d+) on Z_2835: \[([0-9, ]+)\]", line)
        if mm:
            B = [int(x) for x in mm.group(3).split(",")]
            out.append((f"placement {mm.group(1)}", B))
    return out


def direct_overlaps(bad, half=False):
    N = bad.size
    table = bad.astype(np.uint8)
    idx = np.nonzero(bad)[0].astype(np.int32)
    top = N // 2 if half else N
    ov = np.empty(top, dtype=np.int64)
    step = 128
    for a in range(0, top, step):
        pats = np.arange(a, min(top, a + step), dtype=np.int32)
        ov[a:a + pats.size] = table[idx[None, :] ^ pats[:, None]].sum(axis=1, dtype=np.int64)
    return ov


def wht(a):
    a = a.copy()
    h = 1
    N = a.size
    while h < N:
        a = a.reshape(-1, 2, h)
        x = a[:, 0, :] + a[:, 1, :]
        y = a[:, 0, :] - a[:, 1, :]
        a = np.stack([x, y], axis=1).reshape(-1)
        h *= 2
    return a


def transform_overlaps(bad):
    f = bad.astype(np.int64)
    F = wht(f)
    G = wht(F * F)
    assert np.all(G % bad.size == 0)
    return G // bad.size


def describe(pat, B):
    return [B[k] for k in range(len(B)) if (pat >> k) & 1]


def main():
    names = sys.argv[2:]
    cases = placements(sys.argv[1]) + OTHERS
    assert len(cases) == 12
    res = []
    for name, B in cases:
        if names and name not in names:
            continue
        t0 = time.time()
        m = len(B)
        N = 1 << m
        c, bad, per, least = cnt18.count(B, NP)
        assert np.array_equal(bad, bad[::-1])
        t1 = time.time()
        ov = direct_overlaps(bad)
        t2 = time.time()
        ov2 = transform_overlaps(bad)
        same = bool(np.array_equal(ov, ov2))
        full = N - 1
        assert ov[0] == c and ov[full] == c
        assert np.array_equal(ov, ov[::-1])  # pattern and complementary pattern
        mn = int(ov.min())
        argm = np.nonzero(ov == mn)[0]
        vals, cnts = np.unique(ov, return_counts=True)
        # single elements
        single = [int(ov[1 << k]) for k in range(m)]
        # the least pattern with the fewest odd elements
        wts = np.array([bin(int(p)).count("1") for p in argm])
        best = int(argm[np.argmin(wts)])
        lifted = [b if (b % 2) == ((best >> k) & 1) else b + NP for k, b in enumerate(B)]
        assert all(x % NP == b for x, b in zip(lifted, B))
        c2, bad2, per2, least2 = cnt18.count(lifted, 2 * NP)
        r = dict(name=name, B=B, count=c, least_overlap=mn, patterns_with_least=int(argm.size),
                 transform_agrees_for_all_patterns=same, single=single,
                 smallest_values=[(int(v), int(k)) for v, k in zip(vals[:6], cnts[:6])],
                 weights_of_least=sorted(set(int(w) for w in wts)),
                 a_least_pattern_odd_elements=describe(best, B), lift=sorted(lifted), lift_count=c2,
                 predicted=2 * c - mn, seconds_direct=round(t2 - t1, 1))
        res.append(r)
        print(f"{name}: {B}\n   bad modulo 2835: {c}; least overlap over all {N} patterns (direct): {mn}, at {argm.size} patterns "
              f"(numbers of odd elements among them: {sorted(set(int(w) for w in wts))}); transform = direct for all patterns: {same}\n"
              f"   smallest overlaps (value, patterns): {r['smallest_values']}\n"
              f"   overlap when one element alone is odd, element by element: {single}\n"
              f"   a least pattern: odd elements {describe(best, B)}; lift {sorted(lifted)} on Z_5670: counted from the definition "
              f"{c2}; twice the count less the overlap {2 * c - mn}; {'AGREE' if c2 == 2 * c - mn else 'DIFFER'}\n"
              f"   seconds: bad set {t1 - t0:.1f}, direct overlaps {t2 - t1:.1f}", flush=True)
        np.save(f"ov-{name.replace(' ', '_').replace(chr(39), '')}.npy", ov.astype(np.int32))
    tag = "-".join(n.replace(" ", "_").replace("'", "") for n in names) if names else "all"
    json.dump(res, open(f"twist18-{tag}.json", "w"), indent=1)


if __name__ == "__main__":
    main()
