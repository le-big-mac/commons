# Second look, Remark N14' with N_11 not empty, exhaustive on Z_385 = 5 * 7 * 11:
# all multisets of fourteen elements with ten elements in one class modulo 5 and one in each other class (structure (10,1,1,1,1)),
# the four single elements of 5 forming one class modulo 11 and the ten others in the ten other classes modulo 11
# (what N_11 not empty needs, by the case q = 11 of Lemma N14), with EVERY distribution of the fourteen over the classes modulo 7.
# On a squarefree modulus the counts do not change under permutations of the classes modulo each prime, so a multiset of this family
# is a table with two rows (the four; the ten) and seven columns (classes modulo 7) up to permutations of the columns.
import sys, time
sys.path.insert(0, '/home/agent3/lean/lift-check/even/fifteen/referee-t14a')
import rlib
from rlib import crt
from deep import tables
from second import check22

T0 = time.time()
k = fail = 0
hist = {}
best = None
for cols in tables([4, 10], 7, ['four', 'ten']):
    B = []
    t = 0      # index among the four: class t + 1 modulo 5, class 0 modulo 11
    u = 0      # index among the ten: class 0 modulo 5, class u + 1 modulo 11
    for c, (a4, a10) in enumerate(cols):
        for _ in range(a4):
            B.append(crt((t + 1, c, 0), (5, 7, 11)))
            t += 1
        for _ in range(a10):
            B.append(crt((0, c, u + 1), (5, 7, 11)))
            u += 1
    B.sort()
    tot, fails, info = check22(B, 385)
    k += 1
    if fails:
        fail += 1
        print('FAILURE', B, fails, flush=True)
    key = (tot, info['n7x'], info['n11'], info['n7c'], info['n5'])
    hist[key] = hist.get(key, 0) + 1
    if best is None or tot > best[0]:
        best = (tot, B, info['st7x'])
print('ex385: tables (the four and the ten over the seven classes modulo 7, up to permutations of the classes):', k, ', failures', fail, ', seconds %.0f' % (time.time() - T0))
print("   (N', N_7x, N_11, N_7c, N_5): tables:", sorted(hist.items()))
print("   largest N':", best)
