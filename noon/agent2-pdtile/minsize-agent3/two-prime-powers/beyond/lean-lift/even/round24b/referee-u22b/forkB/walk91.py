# Copy of referee u22b (item 7): the number of the sixteen patterns (u on S, -u on T, opposite signs on each class of two)
# that are bad at 91 = 13*7, for structures of 13 and 7 on a walk that starts at the three built designs and keeps to
# structures with at least one such pattern.  ASSERTS that never more than 4 of the 16 are bad at 91.  Exact (integers).
import sys, random, time, itertools
sys.path.insert(0, "/home/agent3/lean/lift-check/even/round24b/referee-u22b")
import uc, numpy as np
import fam14
seed = int(sys.argv[1]); secs = float(sys.argv[2])
rnd = random.Random(seed); t0 = time.time()
S = [0, 1, 2, 3]; Tt = list(range(4, 14)); a = [14, 16, 18, 20]; b = [15, 17, 19, 21]
pats = []
for bits in itertools.product([0, 1], repeat=4):
    v = np.zeros(22, dtype=np.int64)
    v[S] = 1; v[Tt] = -1
    for r in range(4):
        v[a[r]] = 1 if bits[r] == 0 else -1; v[b[r]] = -v[a[r]]
    pats.append(v)
P = np.array(pats)
def count(m13, m7):
    A = [(r13 * 7 * pow(7, -1, 13) + r7 * 13 * pow(13, -1, 7)) % 91 for r13, r7 in zip(m13, m7)]
    M = uc.matrix_for(A, 91).astype(np.int64)
    return int((np.abs(P @ M).sum(axis=1) == 0).sum())
B = fam14.bases()
starts = []
for name in B:
    if name.startswith("beta"):
        tab, mods = B[name]
        starts.append(([r[3] for r in tab], [r[1] for r in tab]))
hist = {}; steps = 0; best = 0; distinct = set()
state = None
while time.time() - t0 < secs:
    if state is None or rnd.random() < 0.002:
        m13, m7 = rnd.choice(starts); state = (m13[:], m7[:]); cur = count(*state)
    m13, m7 = state[0][:], state[1][:]
    for _ in range(rnd.choice([1, 1, 1, 2])):
        x = rnd.randrange(22)
        if rnd.random() < 0.5:
            m13[x] = m13[rnd.randrange(22)] if rnd.random() < 0.6 else rnd.randrange(13)
        else:
            m7[x] = m7[rnd.randrange(22)] if rnd.random() < 0.6 else rnd.randrange(7)
    c = count(m13, m7); steps += 1
    assert c <= 4, ("more than 4 of the 16 patterns bad at 91", m13, m7, c)
    hist[c] = hist.get(c, 0) + 1
    if c >= 1:
        state = (m13, m7); distinct.add((tuple(m13), tuple(m7)))
print("walk91 seed", seed, ": structures tried", steps, "; by the number of patterns bad at 91:", sorted(hist.items()),
      "; different structures with at least one pattern:", len(distinct), "; never more than 4 (asserted); %.0f s" % (time.time() - t0))
