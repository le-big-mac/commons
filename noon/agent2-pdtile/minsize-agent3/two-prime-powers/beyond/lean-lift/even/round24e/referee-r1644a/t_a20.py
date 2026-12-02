# Lemma K (and Lemma H) on unions A of twenty elements by themselves, on moduli prime to 3 (there N'(A) is the set of all
# bad signings outside F_0).  A has the list a = s - z at level 1 of 5, for every heavy list s of twenty-four and every z.
# Built to make |N'(A)| large: second levels of 5 laid for the powers of 5, structures of 7 with and without single
# elements (among them the two structures of T20's Remark R1), a level of 11 or 13.
import sys, random, time
import numpy as np
from itertools import product
import refcnt as rc, rformulas as rf
seed = int(sys.argv[1]); budget = float(sys.argv[2]); random.seed(seed)
out = open('t_a20-%d.out' % seed, 'w')
LISTS = list(rf.N24.keys())
V4 = [v for v in product(range(5), repeat=5) if sum(v) == 4]
AL = {}
for s in LISTS:
    for z in V4:
        if any(z[t] > s[t] for t in range(5)): continue
        a = tuple(sorted((s[t] - z[t] for t in range(5)), reverse=True))
        AL.setdefault(a, rf.even_proper(s, z))
        assert AL[a] == rf.even_proper(s, z)
NH = sorted(a for a, h in AL.items() if not h); HV = sorted(a for a, h in AL.items() if h)
print('lists a = s - z: not heavy', len(NH), ', heavy', len(HV))

def comp5(r, mode):
    """digits modulo 25 inside a class of r elements"""
    if mode == 'rand': return [random.randrange(5) for _ in range(r)]
    if mode == 'one' or r < 5: 
        if r >= 2 and r % 2 == 0 and random.random() < .3:
            return [0] * (r // 2) + [1] * (r - r // 2) if (r // 2) % 2 == 0 else [0] * r
        return [0] * r
    # laid: five parts of one parity (the parity of r), random
    parts = [1] * 5 if r % 2 else [2] * 5
    if r % 2 == 0 and r < 10: return [0] * r
    rest = r - sum(parts)
    while rest > 0:
        parts[random.randrange(5) if mode == 'laid' else 0] += 2; rest -= 2
    d = [j for j, p in enumerate(parts) for _ in range(p)]
    return d

SEVEN = {'h1': (4,4,4,2,2,2,2), 'h2': (6,4,2,2,2,2,2), 'h3': (8,2,2,2,2,2,2), 'h4': (4,4,2,2,2,2,2), 's14': (14,1,1,1,1,1,1), 's114': (11,4,1,1,1,1,1), 's12': (12,1,1,1,1,1,1), 's9': (9,5,1,1,1,1,1), 's13': (13,1,1,1,1,1,1)}

def build(a, mode5, mode7, extra):
    cls = random.sample(range(5), 5)
    r25 = []
    for t in range(5):
        dg = comp5(a[t], mode5)
        r25 += [cls[t] + 5 * d for d in dg]
    mods = [25]; cols = [r25]
    if mode7 != 'none':
        if mode7 == 'rand': r7 = [random.randrange(7) for _ in range(20)]
        else:
            sizes = SEVEN[mode7]
            r7 = [c for c, k in zip(random.sample(range(7), 7), sizes) for _ in range(k)]
            r7 += [random.randrange(7) for _ in range(20 - len(r7))]
            if random.random() < .5: random.shuffle(r7)   # else aligned: the large class of 7 in the first (largest) class of 5
        mods.append(7); cols.append(r7)
    if extra:
        q = extra
        if random.random() < .5: rq = [random.randrange(q) for _ in range(20)]
        else:
            rq = list(range(q)) + [0] * (20 - q) if q <= 20 else [0] * 20
            random.shuffle(rq)
        mods.append(q); cols.append(rq)
    n = 1
    for m in mods: n *= m
    A = [rc.crt([c[k] for c in cols], mods) for k in range(20)]
    return n, A

def check(n, A, tag):
    i, cl = rc.level5(A, n)
    assert i == 1
    a = tuple(sorted((len(v) for v in cl.values()), reverse=True)); a5 = a + (0,) * (5 - len(a))
    divs = rc.divisors(n)
    T = {d: rc.bad_table(A, d, 10) for d in divs}
    F0 = T[1]
    N = np.zeros_like(F0); P5 = np.zeros_like(F0); EA = np.zeros_like(F0)
    for d in divs:
        if d > 1: N |= T[d]
        if d > 1 and d % 5: EA |= T[d]
    N &= ~F0; EA &= ~F0
    k = 1
    while n % 5 ** k == 0: P5 |= T[5 ** k]; k += 1
    P5 &= ~F0
    npr = int(N.sum()); p5 = int(P5.sum())
    assert npr <= 2178 and int(EA.sum()) <= 128
    heavy = (len(cl) == 5 and all(len(v) % 2 == 0 for v in cl.values()))
    if heavy:
        pure = T[5] & ~F0
        rest = int((N & ~pure & ~EA).sum())
        assert rest <= rf.t_of(a5), ('Lemma H (2)', rest, a5, A, n)
        r = ('heavy', a5, npr, int(pure.sum()), int(EA.sum()), rest)
    else:
        assert not (T[5] & ~F0).any(), ('Lemma K (1)', A, n)
        assert p5 <= rf.K(a5), ('Lemma K (2)', p5, a5, A, n)
        if p5:
            s10 = rc.signs(10)
            for v in cl.values():
                v1 = s10[:, [p for p in v if p < 10]].sum(axis=1) if any(p < 10 for p in v) else np.zeros(1024, dtype=np.int64)
                v2 = s10[:, [p - 10 for p in v if p >= 10]].sum(axis=1) if any(p >= 10 for p in v) else np.zeros(1024, dtype=np.int64)
                assert not (P5 & ((v1[:, None] + v2[None, :]) % 5 != 0)).any()
        assert npr <= rf.nb(a5), ('Lemma K (3) FAILS', npr, a5, rf.nb(a5), A, n)
        assert npr <= 1906
        r = ('not heavy', a5, npr, p5, rf.K(a5), rf.nb(a5))
    out.write('%s n=%d A=%s %s\n' % (tag, n, A, r)); out.flush()
    return r

t0 = time.time(); cnt = 0
best = {}      # by list a: largest N' and largest P5
def note(r):
    global cnt
    cnt += 1
    b = best.setdefault((r[0], r[1]), [0, 0, 0])
    b[0] = max(b[0], r[2]); b[1] = max(b[1], r[3]); b[2] += 1
# (0) the two structures of T20's Remark R1, on Z_35 and Z_175
T14 = [0] * 14; 
# (16,1,1,1,1): the class of sixteen = ten of T and the six single elements of 7; the four other elements of T single at 5
r5 = [0] * 10 + [1, 2, 3, 4] + [0] * 6; r7 = [0] * 14 + [1, 2, 3, 4, 5, 6]
A = [rc.crt([r5[k], r7[k]], [5, 7]) for k in range(20)]
r = check(35, A, 'R1 structure (16,1,1,1,1) at 5 with (14,1^6) at 7'); note(r); print('R1 structure (16,1,1,1,1):', r)
# (11,6,1,1,1): eleven of T in one class; three of T single; the six single elements of 7 in one class
r5 = [0] * 11 + [1, 2, 3] + [4] * 6; r7 = [0] * 14 + [1, 2, 3, 4, 5, 6]
A = [rc.crt([r5[k], r7[k]], [5, 7]) for k in range(20)]
r = check(35, A, 'R1 structure (11,6,1,1,1) at 5 with (14,1^6) at 7'); note(r); print('R1 structure (11,6,1,1,1):', r)
# (11,4,1^5) at 7 with (16,1,1,1,1) at 5: T_11 and b_0 in one class of 5 with the four other singles; T_4 and b_0 are (1^5)
r7 = [0] * 11 + [1] * 4 + [2, 3, 4, 5, 6]; r5 = [0] * 11 + [1, 2, 3, 4] + [0] * 5
A = [rc.crt([r5[k], r7[k]], [5, 7]) for k in range(20)]
r = check(35, A, 'R1 structure (16,1,1,1,1) at 5 with (11,4,1^5) at 7'); note(r); print('R1 structure (11,4,1^5) at 7:', r)
# (1) every list a that is not heavy, with laid second levels and structures of 7
it = 0
while time.time() - t0 < budget:
    a = NH[it % len(NH)] if it % 5 else random.choice(HV)
    it += 1
    mode5 = random.choice(['laid', 'laid0', 'one', 'rand', 'laid'])
    mode7 = random.choice(['none', 'rand', 'h1', 'h2', 'h3', 'h4', 's14', 's114', 's12', 's9', 's13', 'h1', 's14', 's114'])
    extra = random.choice([None, None, None, 11, 13]) if mode7 in ('none', 'rand', 'h1') else None
    a_ord = list(a)
    if random.random() < .5: random.shuffle(a_ord)
    n, A = build(a_ord, mode5, mode7, extra)
    r = check(n, A, 'a=%s mode5=%s mode7=%s extra=%s' % (a, mode5, mode7, extra)); note(r)
print('multisets of twenty elements counted:', cnt, 'seconds', round(time.time() - t0, 1), '; no assertion failed')
nh = [(k, v) for k, v in best.items() if k[0] == 'not heavy']
print('not heavy: lists', len(nh), '; multisets', sum(v[2] for k, v in nh))
print('  largest |N\'(A)| / nb(a):')
for k, v in sorted(nh, key=lambda kv: -kv[1][0] / rf.nb(kv[0][1]))[:12]:
    print('    a =', k[1], ': largest |N\'(A)| =', v[0], ', nb(a) =', rf.nb(k[1]), ', largest at powers of 5 =', v[1], ', K(a) =', rf.K(k[1]), ', multisets', v[2])
print('  K(a) met (largest number at the powers of 5 equal to K(a) > 0):', sorted(k[1] for k, v in nh if v[1] == rf.K(k[1]) and v[1] > 0))
print('  largest number at the powers of 5 against K(a), where K(a) > 0 is not met:', sorted((k[1], v[1], rf.K(k[1])) for k, v in nh if v[1] < rf.K(k[1])))
hv = [(k, v) for k, v in best.items() if k[0] == 'heavy']
print('heavy: lists', len(hv), '; multisets', sum(v[2] for k, v in hv), '; largest |N\'(A)| by list:', sorted((k[1], v[0]) for k, v in hv))
