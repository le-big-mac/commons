# Two things the text does not draw, tested: (1) the lists of the multisets with exactly 17390 and exactly 17388 that the
# proof of Corollary 5 yields; (2) the brief's multiset reduced modulo the divisors of 255255 that drop one prime.
import sys, random, time
from collections import Counter
sys.path.insert(0, '/home/agent3/lean/lift-check/even/seventeen/referee-t17b')
import main17 as M
from rcount import count_bad

B0 = [241605, 88011, 24585, 68565, 248460, 112710, 65065, 159450, 53592, 133595, 43428, 91845, 249249, 192045, 189615, 223650, 111825]
for p in (17, 13, 11, 7, 5, 3):
    n = 255255 // p
    B = [b % n for b in B0]
    info, fails = M.analyse(B, n)
    print('the known multiset modulo %d (without the prime %d): %d bad signings; 3-split %r; assertions failed: %r' % (n, p, info['count'], info['split'], fails))

def gen_y5(rng):
    """3-split (15,1,1), u_1 = u_2 modulo 5, the sixteen elements with a structure of 5 of even sizes (so that Y_5 can be nonempty)."""
    pos = list(range(17)); rng.shuffle(pos)
    u1, u2 = pos[0], pos[1]; rest = pos[2:]
    mods = []; res = []
    q, r = M.lay(rng, 3, [rest, [u1], [u2]]); mods.append(q); res.append(r)
    sizes = rng.choice([(4, 4, 4, 2, 2), (4, 4, 4, 2, 2), (6, 4, 2, 2, 2), (8, 2, 2, 2, 2)])
    o = [u1] + rest; rng.shuffle(o)
    parts = M.cut(o, sizes)
    for part in parts:
        if u1 in part:
            part.append(u2)
    q, r = M.lay(rng, 5, parts); mods.append(q); res.append(r)
    for p, L in ((7, M.L7), (11, M.L11), (13, M.L13), (17, M.L17)):
        o = list(range(17)); rng.shuffle(o)
        q, r = M.lay(rng, p, M.cut(o, list(rng.choice(L)))); mods.append(q); res.append(r)
    B, n = M.crt(res, mods)
    return B, n, "y5"

seed = int(sys.argv[1]); budget = float(sys.argv[2])
y5max = 0; ny5 = 0; y5count = 0
rng = random.Random(seed)
t = time.time(); ncase = 0; nfail = 0; seen = Counter()
while time.time() - t < budget:
    r = rng.random()
    if r < 0.45:
        B, n, kind = M.gen_thm2(rng, "cor5")
    elif r < 0.6:
        B, n, kind = M.gen_thm2(rng, "fam")
    elif r < 0.75:
        B, n, kind = M.gen_target(rng)
    else:
        B, n, kind = gen_y5(rng)
    info, fails = M.analyse(B, n)
    if kind == "y5":
        ny5 += 1
        y5max = max(y5max, info["yq"][5]); y5count = max(y5count, info["count"])
    ncase += 1
    c = info['count']
    if info['split'] == (15, 1, 1):
        h5, h7, s11, s13, s13b, l17 = info['struct']
        vii, viii, ix = info['conds']
        base, alpha, beta, gamma, one_each = info['cor5']
        is90 = bool(base and ((s13 and not ix and not l17) or (s13b and (one_each != (not l17)))))
        is88 = bool((h5 and h7 and s11 and s13 and l17 and vii and not viii) or (base and s13b and one_each and not l17))
        if (c == 17390) != is90:
            fails.append('list of 17390: count %d, conditions %r' % (c, is90))
        if (c == 17388) != is88:
            fails.append('list of 17388: count %d, conditions %r' % (c, is88))
        if c < 17388:
            pass
        if c not in (17394, 17392, 17390, 17388) and c > 17386:
            fails.append('a count above 17386 outside the four lists')
        if c >= 17386:
            seen[c] += 1
    if fails:
        nfail += 1
        print('FAILURE', fails, B, n, info, flush=True)
print("extra seed %d: %d multisets, %d with a failed assertion; counts from 17386 up and how often: %r; %.0f seconds" % (seed, ncase, nfail, sorted(seen.items()), time.time() - t))
print("of them built for Y_5: %d; largest Y_5 met %d; largest count among them %d" % (ny5, y5max, y5count))
