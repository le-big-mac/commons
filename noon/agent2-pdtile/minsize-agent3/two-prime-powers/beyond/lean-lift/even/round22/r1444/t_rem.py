"""R1444, after the reports: Remark Z572 (2) and Remark C4 on multisets of the row near the named ones (p22.pieces asserts the clauses of
the text as returned for each).  ASSERTED: if no level of 5 is live for C: |Z(C)| <= 572 and the column III outside N'(B) <= 20592;
if Y (Z) is one element four times: |S' minus N'(B)| <= 4 |N'(C u Y)| <= 2176 and the row <= 131362; if moreover B is (8,4,4,4,2) at 5
and no level of 5 is live for C: the row <= 130550.
usage: t_rem.py SEED SECONDS"""
import sys, time, random
from collections import Counter
import lib22, p22
seed, secs = int(sys.argv[1]), float(sys.argv[2]); rng = random.Random(seed)
P = lambda L: sorted(L + L)
T14X = [97, 97, 127, 127, 298, 298, 469, 469, 481, 481, 500, 500, 870, 870]
NAMED = [(8505, P([15, 873, 2967, 3873, 5701, 5701, 6279, 6549, 7512, 8291, 8291])), (8505, P([1206, 1953, 4779, 6387, 6429, 6483, 8196, 8320, 8320, 8390, 8390])),
         (8505, P([540, 1271, 1271, 1917, 2592, 4224, 5523, 7425, 7479, 8131, 8131])), (2835, sorted([3 * x for x in T14X] + [1] * 4 + [2] * 4)),
         (2835, sorted([3 * x for x in T14X] + [1891] * 4 + [1892] * 4)), (105, P([21, 57, 72, 3, 18, 54, 69, 70, 70, 35, 56]))]
def live(A, p, i):
    cls = {}
    for a in A: cls.setdefault(a % p ** (i - 1), set()).add(a % p ** i)
    return any(len(s) == p for s in cls.values())
def near():
    n, B = rng.choice(NAMED); B = list(B)
    for _ in range(rng.randint(1, 2)):
        i = rng.randrange(22); r = rng.random()
        if r < 0.5:
            p = rng.choice([5, 7, 5]); x = (B[i] + (n // p) * rng.randrange(1, p)) % n
        elif r < 0.8: x = (B[i] + 3 * (n // 3) // rng.choice([3, 9]) * rng.randrange(1, 3)) % n if n % 27 == 0 else B[i]
        else:
            j = rng.randrange(22); x = B[j] if (B[j] - B[i]) % 3 == 0 else B[i]
        if (x - B[i]) % 3: continue
        for jx in [jj for jj in range(22) if B[jj] == B[i]][:rng.choice([2, 2, 4, 4])]: B[jx] = x
    return n, B
t0 = time.time(); k = 0; cnt = Counter(); top = Counter()
while time.time() - t0 < secs:
    n, B = NAMED[k] if k < len(NAMED) else near(); k += 1
    j0, cls = lib22.split3(B, n)
    if j0 is None or tuple(len(c) for c in cls) != (14, 4, 4): continue
    r = p22.pieces(B, n); p22.assert_row(r, B, n); C, Y, Z = cls; XC = [B[i] for i in C]
    lv = any(live(XC, 5, i) for i in range(1, 4) if n % 5 ** i == 0)
    cY = len(set(B[i] for i in Y)) == 1; cZ = len(set(B[i] for i in Z)) == 1; cnt['multisets'] += 1
    if not lv:
        assert r['ZC'] <= 572 and r['III-N'] <= 20592, ('Z572', n, B, r['ZC']); cnt['no level of 5 live for C'] += 1; top['column, no level of 5 live for C'] = max(top['column, no level of 5 live for C'], r['III-N'])
    if cY: assert r['S-N'] <= 4 * r['NAY'] <= 2176, ('C4', n, B)
    if cZ: assert r['S-N'] <= 4 * r['NAZ'] <= 2176, ('C4', n, B)
    if cY or cZ:
        assert r['out'] <= 131362; cnt['a constant class of four'] += 1; top['|S\' minus N\'(B)| with a constant class'] = max(top['|S\' minus N\'(B)| with a constant class'], r['S-N'])
        if r['five'] == (8, 4, 4, 4, 2) and not lv:
            assert r['out'] <= 130550, ('C4 planner', n, B, r['out']); cnt['(8,4,4,4,2), a constant class, no level of 5 live for C'] += 1
            top['row under the planner\'s structure'] = max(top['row under the planner\'s structure'], r['out'])
print('seed %d: %s in %.0f seconds; no assertion failed' % (seed, dict(cnt), time.time() - t0))
for key in sorted(top): print('   largest %s: %d' % (key, top[key]))
