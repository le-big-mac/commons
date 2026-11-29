"""Numbers of the text: the terms of Lemma 1 for thirteen elements by 3-split, the bounds for one live level by structure,
the counts of the pure events."""
from lib13 import *
print('terms of Proposition 3 by 3-split, thirteen elements, in 4096ths:')
rows = []
for k in (1, 2, 3):
    for s in partitions(13, k): rows.append((term3(s) * 4096, s))
rows.sort(reverse=True)
for t, s in rows: print('  ', s, t)
print('largest other than (11,1,1):', max(t for t, s in rows if s != (11, 1, 1)))
for q in (5, 7, 11, 13):
    out = []
    for R in range(0, 13 - q + 1):
        for s in partitions(13 - R, q):
            k = sum(1 for r in s if r == 1)
            if k == 0 and (s, R) not in NOSINGLE: print('MISSING', s, R); continue
            out.append((lam(s, R) * 4096, s, R))
    out.sort(reverse=True)
    print('q = %d: %d structures; largest bounds (4096ths):' % (q, len(out)), [(str(t), s, R) for t, s, R in out[:6]])
    print('   structures without a single element:', [(str(t), s, R) for t, s, R in out if 1 not in s])
# pure events at a power of 5 for thirteen elements: one full group with odd sizes, common sum s, R even outside with sum 0 in each class
best = []
for R in range(0, 9, 2):
    for s in partitions(13 - R, 5):
        if any(r % 2 == 0 for r in s): continue
        cnt = sum(__import__('math').prod(comb(r, (r + v) // 2) for r in s) for v in range(-13, 14, 2) if abs(v) <= min(s))
        best.append((cnt * comb(R, R // 2), s, R))
best.sort(reverse=True)
print('pure power of 5, thirteen elements: upper counts of signings (of 8192) by structure:', best[:8])
# N_7 for thirteen elements by structure: 2 * prod n(r) * Omega(R)
nn = {1: 1, 2: 0, 3: 3, 4: 1, 5: 10, 6: 4, 7: 35}
out = []
for R in range(0, 7):
    for s in partitions(13 - R, 7):
        v = 2
        for r in s: v *= nn[r]
        v *= 1 if R == 0 else 0 if R == 1 else 2 ** (R - 1)
        out.append((v, s, R))
out.sort(reverse=True)
print('N_7, thirteen elements: bounds (signings of 8192) by structure:', out[:8], 'structures:', len(out))
out = []
for R in range(0, 3):
    for s in partitions(13 - R, 11):
        v = 2
        for r in s: v *= nn[r]
        v *= 1 if R == 0 else 0 if R == 1 else 2 ** (R - 1)
        out.append((v, s, R))
print('N_11, thirteen elements:', sorted(out, reverse=True))
# twelve elements: N'_7 by structure (pure 5-power below): n'(r) = signings of the class given v
n7 = {1: 1, 2: 0, 3: 3, 4: 1, 5: 10, 6: 3}
out = []
for R in range(0, 6):
    for s in partitions(12 - R, 7):
        v = 2
        for r in s: v *= n7[r]
        out.append((v, s, R))
print('twelve elements, level of 7, product over the full group alone (signings of 4096; outside elements and "sum not 0" not yet counted):', sorted(out, reverse=True))
