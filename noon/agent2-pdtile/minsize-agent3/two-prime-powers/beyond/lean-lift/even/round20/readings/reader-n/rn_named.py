# Counts, from the definition, of the multisets named in the brief.  usage: rn_named.py CASE [CASE ...]
import sys, time, json
import numpy as np
from rn_core import bad_set, first_split, class_sizes_levels, divisors


def pairs(xs):
    out = []
    for x in xs:
        out += [x, x]
    return out


CASES = {
    "record20": (2835, [7, 7, 697, 697, 1060, 1060, 1504, 1504, 1540, 1540, 1878, 1878, 1954, 1954, 2101, 2101, 2228, 2228, 2371, 2371], 219190),
    "s866": (14175, [1435, 1435, 1940, 1940, 5004, 5004, 5125, 5125, 7070, 7070, 8150, 8150, 8151, 8151, 9678, 9678, 10705, 10705, 11877, 11877], 218824),
    "s1064a": (14175, pairs([891, 1299, 1302, 3160, 3573, 4149, 6320, 7750, 9505, 14015]), 218728),
    "s1064b": (14175, pairs([656, 777, 1061, 7321, 7503, 7779, 8100, 9076, 9327, 9616]), 218728),
    "s1244": (2835, pairs([591, 643, 684, 1176, 1227, 1275, 1467, 2533]) + [1973] * 4, 218722),
    "s884": (4725, pairs([135, 650, 1351, 1627, 1678, 1729, 2655, 3350, 3690, 4320]), 218212),
    "lift5670": (5670, [7, 2350, 2350, 2506, 2506, 2764, 2764, 2842, 3532, 3532, 4300, 4300, 5118, 5118, 5206, 5206, 5468, 5468, 5554, 5554], 438380),
    "lift5670mod2835": (2835, [x % 2835 for x in [7, 2350, 2350, 2506, 2506, 2764, 2764, 2842, 3532, 3532, 4300, 4300, 5118, 5118, 5206, 5206, 5468, 5468, 5554, 5554]], 219190),
    "m22": (2835, [104, 104, 752, 752, 827, 827, 1201, 1201, 1223, 1223, 1757, 1757, 2000, 2000, 2249, 2249, 2706, 2706, 2708, 2708, 2780, 2780], 836512),
    "m24": (2835, [479, 479, 617, 617, 625, 625, 625, 625, 881, 881, 1232, 1232, 1395, 1395, 1395, 1395, 1826, 1826, 2063, 2063, 2243, 2243, 2804, 2804], 3204966),
}

rng = np.random.default_rng(20261130)
for name in sys.argv[1:]:
    n, B, theirs = CASES[name]
    t0 = time.time()
    bad, per = bad_set(B, n, rng)
    sec = time.time() - t0
    cnt = int(bad.sum())
    j, fs = first_split(B, n)
    print("CASE %s: Z_%d, %d elements %s" % (name, n, len(B), B))
    print("  count %d of %d; brief's %d; %s; %.1f s" % (cnt, 1 << len(B), theirs, "AGREE" if cnt == theirs else "DIFFER", sec))
    print("  divisors %d; per divisor (d, passed filter and not yet bad, of these bad at d): %s" % (len(divisors(n)), per))
    print("  filter false positives in all: %d" % sum(a - b for _, a, b in per))
    print("  first split: level %s, sizes %s" % (j, fs))
    for p in (3, 5, 7):
        print("  classes by powers of %d: %s" % (p, class_sizes_levels(B, n, p)))
    sys.stdout.flush()
    if len(sys.argv) == 2:
        np.save("bad-%s.npy" % name, np.packbits(bad))
