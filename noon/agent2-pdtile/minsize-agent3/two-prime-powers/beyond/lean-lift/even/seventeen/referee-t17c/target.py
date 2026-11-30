"""Referee's aimed tests: (1) the brief's multiset modulo 85085 with the residues modulo 3 laid anew for a 3-split
(all layings up to the symmetry of the multiset for short classes; aimed seeds and exchanges otherwise);
(2) a climb on the exact count for a fixed 3-split, moving residues modulo one prime (copy, exchange, fresh), the
3-class of two elements, or the second 3-adic digit.  Every multiset counted goes through rowtest.check.
usage: target.py lay SECONDS | target.py climb SEED SECONDS"""
import sys, time, random, itertools
from rowtest import check, cols, crt, SPLITS, STAT, FAIL, DER, BRIEF, gen_built, report
from refcount import split3
PR = [5, 7, 11, 13, 17]
def types():
    t = []
    for e in range(17):
        v = []
        for q in PR[:4]:
            r = BRIEF[e] % q
            v.append(sum(1 for x in BRIEF if x % q == r) == 1)
        t.append(tuple(v))
    return t
TY = types()
def build(classes, n3=3, dig2=None):
    """the brief's residues modulo 85085, residue t modulo 3 on classes[t]"""
    B = [0] * 17
    for t, L in enumerate(classes):
        for e in L:
            r3 = t if dig2 is None else t + 3 * dig2[e]
            B[e] = crt([(r3, n3), (BRIEF[e] % 85085, 85085)])[0]
    return B, n3 * 85085
SEEN = {}
def lay_count(classes):
    key = tuple(sorted(tuple(sorted(TY[e] for e in L)) for L in classes if len(L) > 1)) + tuple(TY[L[0]] for L in classes if len(L) == 1) + (tuple(len(L) for L in classes),)
    if key in SEEN: return SEEN[key]
    B, n = build(classes); res = check(B, n, 'brief, residues modulo 3 laid anew', derived=False)
    SEEN[key] = res['total']; return res['total']
def lay_all(split, t_end):
    best = (0, None); cnt = 0
    a, bb = split[0], split[1]; c = split[2] if len(split) == 3 else 0
    for Cb in itertools.combinations(range(17), bb):
        rest = [e for e in range(17) if e not in Cb]
        for Cc in itertools.combinations(rest, c):
            if time.time() > t_end: return best, cnt, False
            Ca = [e for e in rest if e not in Cc]
            cl = [Ca, list(Cb)] + ([list(Cc)] if c else [])
            v = lay_count(cl); cnt += 1
            if v > best[0]: best = (v, cl)
    return best, cnt, True
def lay_climb(split, rnd, t_end, starts=6, steps=120):
    best = (0, None)
    pools = [[e for e in range(17) if not TY[e][0] and not TY[e][1]], [e for e in range(17) if not TY[e][0] and not TY[e][2]],
             [e for e in range(17) if not TY[e][0]], [e for e in range(17) if not TY[e][1]], list(range(17))]
    for st in range(starts):
        pool = pools[st % len(pools)]; small = sum(split[1:])
        p = list(pool); rnd.shuffle(p); others = [e for e in range(17) if e not in p]; rnd.shuffle(others)
        order = (p + others)                      # the small classes are taken from the pool first
        sm = order[:small]; rnd.shuffle(sm); big = order[small:]
        cl = [big]; pos = 0
        for size in split[1:]: cl.append(sm[pos:pos + size]); pos += size
        cur = lay_count(cl)
        for _ in range(steps):
            if time.time() > t_end: break
            i, j = rnd.sample(range(len(cl)), 2)
            x = rnd.randrange(len(cl[i])); y = rnd.randrange(len(cl[j]))
            cl2 = [list(L) for L in cl]; cl2[i][x], cl2[j][y] = cl[j][y], cl[i][x]
            v = lay_count(cl2)
            if v >= cur: cl, cur = cl2, v
        if cur > best[0]: best = (cur, [list(L) for L in cl])
    return best
# ---------------- climb on residues
def to_B(state):
    r3, a, rq, primes = state
    n = 3 ** a
    for q in primes: n *= q
    B = [crt(([(r3[e] % 3 ** a, 3 ** a)] if a else []) + [(rq[q][e], q) for q in primes])[0] for e in range(17)]
    return B, n
def from_B(B, n):
    a = 0; m = n
    while m % 3 == 0: m //= 3; a += 1
    primes = [q for q in PR if n % q == 0]
    return ([b % 3 ** a for b in B], a, {q: [b % q for b in B] for q in primes}, primes)
def move(state, rnd):
    r3, a, rq, primes = state
    r3 = list(r3); rq = {q: list(v) for q, v in rq.items()}
    k = rnd.random()
    if k < 0.45:
        q = rnd.choice(primes); e, f = rnd.sample(range(17), 2); rq[q][e] = rq[q][f]
    elif k < 0.6:
        q = rnd.choice(primes); e, f = rnd.sample(range(17), 2); rq[q][e], rq[q][f] = rq[q][f], rq[q][e]
    elif k < 0.72:
        q = rnd.choice(primes); e = rnd.randrange(17); rq[q][e] = rnd.randrange(q)
    elif k < 0.8:
        e, f = rnd.sample(range(17), 2)                 # all the residues prime to 3 of e become those of f
        for q in primes: rq[q][e] = rq[q][f]
    elif k < 0.92:
        e, f = rnd.sample(range(17), 2); r3[e], r3[f] = r3[f], r3[e]
    else:
        e = rnd.randrange(17)
        if a >= 2: r3[e] = r3[e] % 3 + 3 * rnd.randrange(3 ** (a - 1))
    return (r3, a, rq, primes)
def climb(split, rnd, t_end, start=None):
    if start is None:
        B, n, kind = gen_built(rnd, split)
    else: B, n = start
    state = from_B(B, n); cur = check(B, n, 'climb start', derived=False)['total']; steps = 0
    while time.time() < t_end:
        st2 = move(state, rnd); B2, n2 = to_B(st2)
        if split3(B2, n2)[0] != split: continue
        v = check(B2, n2, 'climb', derived=False)['total']; steps += 1
        if v >= cur or rnd.random() < 0.02: state, cur = st2, v
    return cur, steps
if __name__ == '__main__':
    t0 = time.time()
    if sys.argv[1] == 'lay':
        secs = float(sys.argv[2]); rnd = random.Random(7)
        for split in [(13, 3, 1), (15, 2), (14, 3), (16, 1), (14, 2, 1), (13, 2, 2), (12, 4, 1)]:
            best, cnt, done = lay_all(split, t0 + secs * 0.45)
            print('lay, all layings of', split, ': layings', cnt, ' complete:', done, ' largest total', best[0], '/ row', sum(cols(split)[:3]), ' classes (positions in the brief\'s list):', best[1], flush=True)
        others = [s for s in SPLITS if len(s) > 1 and s not in ((15, 1, 1), (13, 3, 1), (15, 2), (14, 3), (16, 1), (14, 2, 1), (13, 2, 2), (12, 4, 1))]
        per = (t0 + secs - time.time()) / len(others)
        for split in others:
            best = lay_climb(split, rnd, time.time() + per)
            print('lay, seeds and exchanges for', split, ': largest total', best[0], '/ row', sum(cols(split)[:3]), ' classes:', best[1], flush=True)
        print('different layings counted (up to the symmetry of the multiset):', len(SEEN))
        report('lay', 7, t0)
    else:
        seed, secs = int(sys.argv[2]), float(sys.argv[3]); rnd = random.Random(seed)
        todo = [s for s in SPLITS if len(s) == 3 and s != (15, 1, 1)] + [(15, 2), (14, 3), (12, 5), (10, 7)]
        if len(sys.argv) > 4: todo = [tuple(int(x) for x in a.split(',')) for a in sys.argv[4:]]
        per = secs / len(todo)
        for split in todo:
            cur, steps = climb(split, rnd, time.time() + per)
            print('climb', split, ': steps', steps, ' last total', cur, ' largest total met for this split', STAT[split]['total'], '/ row', sum(cols(split)[:3]), flush=True)
        report('climb', seed, t0)
