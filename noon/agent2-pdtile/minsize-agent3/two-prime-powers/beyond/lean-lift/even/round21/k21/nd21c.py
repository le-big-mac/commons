"""Role K21, after the referee's second look.  The referee's argument for 247554 (its replacement O1): in the
setting M with S_3 disjoint from S_5 and from S_7 and S_5 meeting S_7, if |Z_11| = 1014 and |Z_13| = 278, the count
is at most 247554 (at most 247550 when S_5 and S_7 share three elements).
Systems of single elements at the seven primes (level 1): S_5 and S_7 share four elements (S_5 inside S_7) or three;
S_3 apart from both; T_11 and T_13 both hold S_3 u S_5 u S_7; the rest at random.  |Z_11| and |Z_13| are READ from
the description (setm21.predict) and ASSERTED to be 1014 and 278; the count from the definition (lib21, every
divisor) is ASSERTED equal to the count by the description and at most 247554, and at most 247550 with three shared.
usage: nd21c.py SEED SECONDS"""
import sys, time, random
import lib21, setm21
M = 21
def single(p, S):
    S = sorted(S); assert len(S) == p - 1
    return (p, [1 + S.index(t) if t in S else 0 for t in range(M)])
def pieces(q, Ts):
    res = [None] * M; j = 0
    for T in Ts:
        for t in T: res[t] = j
        j += 1
    for t in range(M):
        if res[t] is None: res[t] = j; j += 1
    assert j == q, (q, j)
    return (q, res)
def make(cols):
    mods = [c[0] for c in cols]; n = 1
    for x in mods: n *= x
    return [lib21.crt([c[1][t] for c in cols], mods) for t in range(M)], n
rng = random.Random(int(sys.argv[1])); SECS = float(sys.argv[2]); t0 = time.time()
cnt = {3: 0, 4: 0}; best = {3: 0, 4: 0}; hits = {3: 0, 4: 0}; BOUND = {4: 247554, 3: 247550}
def fill(core, size):
    rest = [t for t in range(M) if t not in core]; rng.shuffle(rest)
    return set(core) | set(rest[:size - len(core)])
while time.time() - t0 < SECS:
    els = list(range(M)); rng.shuffle(els); s = rng.choice([3, 4])
    A3 = set(els[0:2]); A5 = set(els[2:6]); A7 = set(els[6 - s:12 - s]); V = A3 | A5 | A7
    B, n = make([single(3, A3), single(5, A5), single(7, A7), pieces(11, [sorted(fill(V, 11))]), pieces(13, [sorted(fill(V, 9))]), pieces(17, [sorted(fill(set(), 5))]), pieces(19, [sorted(fill(set(), 3))])])
    pr = setm21.predict(B, n); assert pr is not None and not pr['disjoint']
    S3, S5, S7 = pr['S'][3], pr['S'][5], pr['S'][7]; assert not (S3 & S5) and not (S3 & S7) and len(S5 & S7) == s
    assert 2 * int(pr['Z'][11].sum()) == 1014 and 2 * int(pr['Z'][13].sum()) == 278, (B, n)
    tot = lib21.count(B, n); assert tot == 2 * int(pr['all'].sum()), (B, n)
    assert tot <= BOUND[s], ('the referee\'s 247554', s, B, n, tot)
    cnt[s] += 1; best[s] = max(best[s], tot); hits[s] += tot == BOUND[s]
print('seed %s, %d s: systems with S_3 apart from S_5 and S_7, |Z_11| = 1014 and |Z_13| = 278 (both read from the description and ASSERTED): %d; S_5 inside S_7: %d systems, count <= 247554 ASSERTED, the largest met %d, 247554 met %d times; S_5 and S_7 sharing three: %d systems, count <= 247550 ASSERTED, the largest met %d, 247550 met %d times; in every one the count from the definition = the count by the description (ASSERTED)' % (sys.argv[1], int(time.time() - t0), cnt[3] + cnt[4], cnt[4], best[4], hits[4], cnt[3], best[3], hits[3]))
