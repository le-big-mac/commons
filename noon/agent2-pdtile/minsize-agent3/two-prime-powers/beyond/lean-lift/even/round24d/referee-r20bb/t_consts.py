"""Referee r20bb: the constants of Statements 7 to 12, recomputed from the text's definitions (not from the author's code)."""
from math import comb
from itertools import product
def cs(r, w): return comb(r, (r + w) // 2) if (r + w) % 2 == 0 and abs(w) <= r else 0
def eq(sizes): return sum(__import__('math').prod(cs(s, w) for s in sizes) for w in range(-24, 25) if w != 0)
def brute_eq(sizes):                                   # by enumeration of the class sums, as a second way
    tot = 0
    for sums in product(*[range(-s, s + 1, 2) for s in sizes]):
        if len(set(sums)) == 1 and sums[0] != 0:
            t = 1
            for s, w in zip(sizes, sums): t *= cs(s, w)
            tot += t
    return tot
out = []
def chk(name, got, said):
    out.append('%s: mine %s, the text %s: %s' % (name, got, said, 'EQUAL' if got == said else 'DIFFERENT'))
chk('|T| = 2 C(20,11)', 2 * comb(20, 11), 335920)
chk('five equal sums (6,6,4,4,4)', eq([6, 6, 4, 4, 4]), 28872); chk('(6,6,4,4,2)', eq([6, 6, 4, 4, 2]), 7200); chk('(6,4,4,4,4)', eq([6, 4, 4, 4, 4]), 7692)
for sz, said in (([4, 4, 4, 4, 4, 2, 2], 2048), ([6, 4, 4, 4, 2, 2, 2], 1920), ([6, 6, 4, 2, 2, 2, 2], 1800), ([8, 4, 4, 2, 2, 2, 2], 1792), ([4, 4, 4, 4, 2, 2, 2], 512), ([6, 4, 4, 2, 2, 2, 2], 480), ([4, 4, 4, 2, 2, 2, 2], 128)):
    assert eq(sz) == brute_eq(sz); chk('seven equal sums %s' % sz, eq(sz), said)
def Q7(others, kr): return sum(__import__('math').prod(cs(k, w) for k in others) * cs(kr, w + tau) for w in range(-24, 25) if w != 0 for tau in (2, -2))
chk('Q_7, d_r of two of C', Q7([4, 4, 4, 2, 2, 2], 2), 256); chk('Q_7, d_r of four of C', Q7([4, 4, 2, 2, 2, 2], 4), 224); chk('Q_7, d_r empty (the record)', Q7([4, 4, 4, 4, 2, 2], 0), 512)
# Q_7 by enumeration over the signings of C by class sums and of the pairs, from the conditions of the proof of 9+ (a):
def Q7brute(others, kr):
    tot = 0
    for tau in (2, 0, -2):                               # sum of P = sum of P' = tau
        for w in range(-24, 25):
            if w == 0: continue
            t = cs(kr, w + tau)
            for k in others: t *= cs(k, w)
            # tau = 0 is excluded by the proof (eps would be bad at 7^l); the pairs: one signing each if tau = +-2
            if tau != 0: tot += t
    return tot
assert Q7brute([4, 4, 4, 2, 2, 2], 2) == 256 and Q7brute([4, 4, 2, 2, 2, 2], 4) == 224
chk('|E(C)| for (8,6,6)', sum(cs(8, w) * cs(6, w) ** 2 for w in range(-8, 9) if w != 0), 27232)
chk('27232 + 4544 + 72', 27232 + 4544 + 72, 31848)
chk('Statement 7', 7200 + 2 + 2, 7204)
base = 335920 + 4 * 31850
for nm, S, A, said in (('9 row 1', 7204, 2048 + 8, 501452), ('9 row 2', 7204, 1920 + 8, 501324), ('9 row 3', 7204, 1800 + 8, 501204), ('9 row 4', 7714, 1920 + 8, 501834), ('9 row 5', 7714, 1792 + 8, 501706), ('9 row 6', 7714, 2016, 501922),
                       ('9+ row 4', 7200 + 256 + 2, 1920 + 8, 501578), ('9+ row 5', 7200 + 224 + 2, 1792 + 8, 501418), ('9+ last row, first list', 7714, 1024 + 336, 501266), ('9+ last row, other', 7714, 64 + 336, 500306),
                       ('with 7202 (not the text): row 1', 7202, 2056, 501450), ('row 2', 7202, 1928, 501322), ('row 3', 7202, 1808, 501202), ('9+ last row, other, with 336 (not the text)', 7714, 336, 500242)):
    chk(nm, base + S + 28872 + A, said)
chk('N\' columns', [28872 + a for a in (2056, 1928, 1808, 1928, 1800, 2016, 1360)], [30928, 30800, 30680, 30800, 30672, 30888, 30232])
chk('252 + 76 + 6 + 2', 252 + 76 + 6 + 2, 336); chk('1024', max(128 * 6, 128 * 4, 512 * 2, 480 * 2), 1024)
chk('501954', 335920 + 4 * 31848 + 7714 + 30928, 501954); chk('501954 - 376', 501954 - 376, 501578); chk('total', 501954 + 2704156, 3206110); chk('sum 0', comb(24, 12), 2704156)
chk('(beta) not (16,2,2)', 335920 + 4 * 32346 + 4366 + 30928, 500598); chk('(beta) Z1', 335920 + 4 * 32428 + 4366 + 30928, 500926); chk('(beta) no Z1', 335920 + 4 * 32872 + 4366 + 30928, 502702)
chk('X_W allowed in (beta)', (501954 - 335920 - 4366 - 30928) // 4, 32685)
chk('(beta\'), (gamma)', 335920 + 4 * 32872 + 514 + 30928, 498850); chk('with 1028', 335920 + 4 * 32872 + 1028 + 30928, 499364); chk('(delta2)', 335920 + 4 * 32872 + 2248 + 30928, 500584)
chk('room in row 1 (part 6, item 4)', 501954 - 335920 - 127400 - 30928, 7706); chk('7706 - 7204', 7706 - 7204, 502)
chk('Statement 12: 501452', 335920 + 127400 + 7204 + 30928, 501452); chk('Statement 12: 501922', 335920 + 127400 + 7714 + 30888, 501922)
chk('(beta) with Statement 13', 335920 + 4 * 32328 + 4366 + 30928, 500526)
chk('cost in S and N\' by Statement 9', (7714 + 30928) - (501922 - 335920 - 127400), 40); chk('by 9+', (7714 + 30928) - (501578 - 335920 - 127400), 384)
# parity argument of 9+ (b): the three other lists have both parities; the shape (B)
for nq in ([2, 2, 2, 1, 1, 0, 0], [2, 2, 1, 1, 1, 1, 0], [2, 1, 1, 1, 1, 1, 1]):
    sz = [4 - x for x in nq]; assert sum(sz) == 20 and {s % 2 for s in sz} == {0, 1}
for n1 in range(1, 8):
    n2 = 8 - n1; g1 = [1] * n1 + [2] * (7 - n1); g2 = [1] * n2 + [2] * (7 - n2); assert sum(g1) + sum(g2) == 20
    assert len({s % 2 for s in g1}) == 2 or len({s % 2 for s in g2}) == 2
out.append('parity: each of the three other lists has classes of both parities; in the shape (B), for every n_1 from 1 to 7, a group has classes of one and of two elements: holds')
print('\n'.join(out)); print('DIFFERENT lines: %d of %d' % (sum('DIFFERENT' in o for o in out), len(out) - 1))
