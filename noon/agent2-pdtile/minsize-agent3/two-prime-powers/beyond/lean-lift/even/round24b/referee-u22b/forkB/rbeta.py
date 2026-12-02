# Copy of referee u22b (item 7): random structures of 13 and 7 laid over the frame that the new kind needs
# (D = (10,1^4) at level 2 of 5; T with a single element one group (1^11) at 11; the pairs of Q congruent modulo 11),
# every multiset counted exactly and put through the assertions of fam14.check.
import sys, random, time
import fam14
from fam14 import run, STAT
mode = sys.argv[1]; seed = int(sys.argv[2]); secs = float(sys.argv[3])
rnd = random.Random(seed); t0 = time.time()
S = [0, 1, 2, 3]; Tt = list(range(4, 14)); a = [14, 16, 18, 20]; b = [15, 17, 19, 21]
best = 0
while time.time() - t0 < secs:
    m25 = [0] * 22; m11 = [0] * 22
    for k, s in enumerate(S): m25[s] = 5 * (k + 1)
    for r in range(4): m25[a[r]] = m25[b[r]] = r + 1
    for j, t in enumerate(Tt): m11[t] = j + 1
    for r in range(4): m11[a[r]] = m11[b[r]] = rnd.choice([0, 0, rnd.randrange(11)])
    # 13: a big class c* that holds S and some halves or wholes of the Q; some Q whole in a class with one element of T
    m13 = [None] * 22; free = list(range(2, 13)); rnd.shuffle(free)
    for s in S: m13[s] = 1
    tpool = Tt[:]; rnd.shuffle(tpool)
    for r in range(4):
        z = rnd.random()
        if z < 0.35: m13[a[r]] = 1                                  # a half in the big class
        elif z < 0.55: m13[a[r]] = m13[b[r]] = 1                    # the whole pair in the big class
        elif z < 0.85:                                              # the whole pair in a class with one element of T
            c = free.pop(); m13[a[r]] = m13[b[r]] = c; m13[tpool.pop()] = c
        else:
            c = free.pop(); m13[a[r]] = c; m13[b[r]] = c if rnd.random() < 0.5 else None
    if rnd.random() < 0.3:                                          # two halves b in one class
        c = free.pop() if free else 0
        for r in rnd.sample(range(4), 3):
            if m13[b[r]] is None: m13[b[r]] = c
    rest = [x for x in range(22) if m13[x] is None]
    pool = free + [0]
    for x in rest:
        m13[x] = pool.pop() if pool else rnd.randrange(13)
    # 7: the single elements of 13 in the class 0; the others at random, a pair of Q often together
    cnt = {}
    for x in range(22): cnt[m13[x]] = cnt.get(m13[x], 0) + 1
    m7 = [None] * 22
    for x in range(22):
        if cnt[m13[x]] == 1: m7[x] = 0 if rnd.random() < 0.95 else rnd.randrange(7)
    others = [x for x in range(22) if m7[x] is None]
    cls = list(range(1, 7)); rnd.shuffle(cls)
    for x in others:
        if x in S: m7[x] = cls.pop() if cls and rnd.random() < 0.85 else rnd.randrange(7)
    for r in range(4):
        for x, y in ((a[r], b[r]), (b[r], a[r])):
            if m7[x] is None:
                z = rnd.random()
                if m7[y] is not None and z < 0.5: m7[x] = m7[y]
                elif z < 0.75 and cls: m7[x] = cls.pop()
                elif z < 0.9: m7[x] = rnd.choice([m7[s] for s in S])
                else: m7[x] = rnd.randrange(7)
    for x in range(22):
        if m7[x] is None: m7[x] = 0 if rnd.random() < 0.7 else rnd.randrange(7)
    tab = [list(r) for r in zip(m25, m7, m11, m13)]
    s = run(tab, [25, 7, 11, 13])
    if s["list5"] == (14, 2, 2, 2, 2) and s["exc"] > best:
        best = s["exc"]
        A, n = fam14.build(tab, [25, 7, 11, 13])
        print("  new largest |Exc| =", best, ": A =", sorted(A), "on Z_%d" % n, sorted(s["pairs"].items()), flush=True)
print("MODE rbeta seed", seed, ": multisets", STAT["multisets"], "; with the list (14,2,2,2,2):", STAT["list14"], "; of them with Exc not empty:", STAT["exc_pos"],
      "; largest |Exc|:", STAT["maxexc"])
print("  multisets by (kind 17, kind 13.11, kind beta) numbers of signings:", sorted(STAT["kinds"].items()))
print("  signings bad at a higher level of 5 and at no power of 5, by |sum|:", sorted(STAT["hi_sig"].items()))
print("  no assertion failed; %.0f s" % (time.time() - t0))
