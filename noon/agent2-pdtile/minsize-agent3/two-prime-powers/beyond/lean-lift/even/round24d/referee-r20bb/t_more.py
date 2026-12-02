"""Referee r20bb: (1) the record on Z_467775 recounted with my counter, piece by piece; (2) |Z(C)| from W18's definition for the
class of twenty; (3) multisets of case (alpha) in which |Z(C)| = 31850 and a pair has its two elements in two classes modulo 7
(so X_W <= 31848 by Statement 8), built so that B is still (4,4,4,4,4,2,2) at 7 and (4,2^10) at 11: how many bad signings?
(4) rows 2 and 3 of Statement 9 with the record's laying at 11.
usage: t_more.py SECONDS"""
import sys, time, random
import numpy as np
from collections import Counter
import rfcnt, rfframe as F
limit = float(sys.argv[1]); t0 = time.time(); rng = random.Random(5); n = 467775; MODS = [243, 25, 7, 11]

def zc(C, n):
    """|Z(C)|: the signings of C that are bad at some 3^j e (j >= 1, 3 not dividing e) and at no divisor of this e (1 included)"""
    N = 1 << len(C); divs = rfcnt.divisors(n); bad = {d: rfcnt.bad_at(C, d) for d in divs}
    es = [d for d in divs if d % 3]; Z = np.zeros(N, dtype=bool)
    for e in es:
        Me = np.zeros(N, dtype=bool)
        for g in es:
            if e % g == 0: Me[bad[g]] = True
        j = 1
        while n % 3 ** j == 0:
            cand = np.zeros(N, dtype=bool); cand[bad[3 ** j * e]] = True; Z |= cand & ~Me; j += 1
    return int(Z.sum())

# (1) the record (the multiset of the common brief, as the author's t_record.py has it)
REC = [45270, 45826, 45826, 117603, 117603, 123045, 144075, 159401, 159401, 167160, 176247, 185604, 185604, 210579, 210579, 237630, 254022, 260715, 261378, 261378, 284727, 303312, 378282, 396867]
cl3 = {}
for x in REC: cl3.setdefault(x % 3, []).append(x)
big = [v for v in cl3.values() if len(v) == 20][0]; small = [v for v in cl3.values() if len(v) == 2]
r = F.analyse(big, small[0], small[1], n)
print('the record: ' + F.line(r)); print('   |Z(C)| = %d' % zc(big, n))
print('   mine (bad, outside sum 0, T, S, W, N\', X_W) = %s; the text: (3206110, 501954, 335920, 7714, 127392, 30928, 31848): %s' % (
    (r['total'], r['out'], r['T'], r['S'], r['W'], r['Np'], r['XW']), 'EQUAL' if (r['total'], r['out'], r['T'], r['S'], r['W'], r['Np'], r['XW']) == (3206110, 501954, 335920, 7714, 127392, 30928, 31848) else 'DIFFERENT'), flush=True)

# the record's residues on the modulus without 11 (the text's part 3 says of it: 501944 = 3206100 - 2704156, without a count of its own)
r = F.analyse([x % 42525 for x in big], [x % 42525 for x in small[0]], [x % 42525 for x in small[1]], 42525)
print('the record modulo 42525: ' + F.line(r), flush=True)

CZ = [1717, 5654, 5654, 5879, 5879, 7503, 7503, 9020, 9420, 9550, 10203, 10203, 10360, 10507, 11980, 12127, 12422, 12790, 12822, 13462]
parts = {}
for i, x in enumerate(CZ): parts.setdefault(x % 3, []).append(i)
K8, K6, K6b = sorted(parts.values(), key=lambda p: -len(p))
miss = [w for w in range(5) if all(x % 5 != w for x in CZ)][0]
NQ = {'first': [2, 2, 2, 2, 0, 0, 0], '4433222': [2, 2, 2, 1, 1, 0, 0], '4333322': [2, 2, 1, 1, 1, 1, 0]}

def lay(lst):
    nq = list(NQ[lst]); rng.shuffle(nq); r7 = [None] * 20
    for part, cnt in ((K8, nq), (K6, [2 - x for x in nq]), (K6b, [2 - x for x in nq])):
        slots = [t for t in range(7) for _ in range(cnt[t])]; rng.shuffle(slots)
        for i, w in zip(part, slots): r7[i] = w
    by = {}
    for t in range(7): by.setdefault(4 - nq[t], []).append(t)
    for s in by: rng.shuffle(by[s])
    return r7, by

def make(lst, how):
    r7, by = lay(lst)
    if how == 's1': a, b = by[2][:2]; res = [a, b, a, b]                      # both pairs over the same two classes of two
    elif how == 's1b': a, b = by[2][:2]; res = [a, b, b, a]
    elif how == 's2': a, b = by[3][:2]; c = by[2][0]; res = [a, b, c, c]     # P fills the two classes of three, P' on a class of two
    elif how == 's3': a, b, c, d = by[3][:4]; res = [a, b, c, d]             # the pairs over the four classes of three
    elif how == 's4': a, b = by[3][:2]; c = by[2][0]; res = [a, c, b, c]
    elif how == 'r2': a = by[4][0]; b = by[2][0]; res = [a, a, b, b]
    elif how == 'r3': a, b = by[4][:2]; res = [a, a, b, b]
    elif how == 'r1': a, b = by[2][:2]; res = [a, a, b, b]
    order = sorted(range(20), key=lambda i: CZ[i]); r11 = [None] * 20
    for k, i in enumerate(order): r11[i] = 1 + k // 2
    a3 = 1 + 3 * rng.randrange(81); b3 = 2 + 3 * rng.randrange(81)
    cols = [[3 * (x % 81) for x in CZ] + [a3, a3, b3, b3], [x % 25 for x in CZ] + [miss, miss, miss + 5, miss + 5], r7 + res, r11 + [0, 0, 0, 0]]
    B = [F.crt([col[i] for col in cols], MODS) for i in range(24)]
    return B[:20], B[20:22], B[22:], res

plan = ['r2', 'r3', 's1', 's2', 's3', 's4', 's1b', 'r1']; LIST = {'s1': 'first', 's1b': 'first', 's2': '4433222', 's3': '4333322', 's4': '4433222', 'r1': 'first', 'r2': 'first', 'r3': 'first'}
k = 0; done = 0; best = {}
while time.time() - t0 < limit:
    how = plan[k % len(plan)]; k += 1
    C, P, Pp, res = make(LIST[how], how)
    r = F.analyse(C, P, Pp, n); z = zc(C, n); done += 1
    best[how] = max(best.get(how, (0,)), (r['out'], r['S'], r['W'], r['Np'], r['XW'], z))
    print('%s | list of C %s, pairs modulo 7 %s | %s | |Z(C)| = %d%s' % (how, LIST[how], res, F.line(r), z,
          ' | ABOVE 501578' if r['out'] > 501578 else ''), flush=True)
for h in sorted(best): print('SUMMARY %s: largest (outside sum 0, S, W, N\', X_W, |Z(C)|) = %s' % (h, best[h]))
print('DONE: %d multisets; %.0f s' % (done, time.time() - t0))
