"""Referee r20ha: built and random multisets of the row (20,2,2) for refcount.check.
usage: reffam.py MODE SEED SECONDS
MODE: fam (families through all lists and placements), search (a walk for |S| above the bound of the placement)"""
import sys, time
import numpy as np
from refcount import check, crt, heavy, level5, same_mod, classes
from refnum import HEAVY24, Q as Qfun, less, U22, p as pfun, SIX22

def place5(rng, s, kind, sa=None):
    """residues modulo 5 for C (20), P (2), P' (2): the list s on a random order of the residues; kind:
    in (both pairs inside a class of sa), two (P inside one class, P' inside another), whole2 (as two, P a whole class of two),
    split1 (P split, P' inside a class), splitdiff (both split, not the same two classes), same (both split in the same two)"""
    perm = list(rng.permutation(5)); size = {int(perm[k]): s[k] for k in range(5)}
    cls = list(size)
    def pick(cond):
        c = [x for x in cls if cond(x)]
        return int(c[rng.integers(len(c))]) if c else None
    if kind == 'in':
        a = pick(lambda x: size[x] == sa); P = [a, a]; Pp = [a, a]
    elif kind == 'two':
        a = pick(lambda x: True); b = pick(lambda x: x != a); P = [a, a]; Pp = [b, b]
    elif kind == 'whole2':
        a = pick(lambda x: size[x] == 2)
        if a is None: return None
        b = pick(lambda x: x != a); P = [a, a]; Pp = [b, b]
        if rng.integers(2): P, Pp = Pp, P
    elif kind == 'split1':
        a = pick(lambda x: True); b = pick(lambda x: x != a); c = pick(lambda x: size[x] - (x in (a, b)) >= 2)
        P = [a, b]; Pp = [c, c]
        if rng.integers(2): P, Pp = Pp, P
    elif kind == 'splitdiff':
        while True:
            a = pick(lambda x: True); b = pick(lambda x: x != a); c = pick(lambda x: True); d = pick(lambda x: x != c)
            if {a, b} != {c, d}:
                cnt = {}
                for x in (a, b, c, d): cnt[x] = cnt.get(x, 0) + 1
                if all(size[x] >= v for x, v in cnt.items()): break
        P = [a, b]; Pp = [c, d]
    elif kind == 'same':
        a = pick(lambda x: True); b = pick(lambda x: x != a); P = [a, b]; Pp = [a, b] if rng.integers(2) else [b, a]
    left = dict(size)
    for x in P + Pp: left[x] -= 1
    assert all(v >= 0 for v in left.values())
    C = [x for x in cls for _ in range(left[x])]
    return C, P, Pp

def res7(rng, kind, q=7):
    """residues modulo 7 (or another prime q with kind eq, eqq, cross, rand)"""
    if kind == 'rec':      # B is (4,4,4,4,4,2,2) with P u P' a class of four: A is (4,4,4,4,2,2,2)
        perm = list(rng.permutation(7)); sizes = [4, 4, 4, 4, 2, 2]
        C = [int(perm[k + 1]) for k in range(6) for _ in range(sizes[k])]; rng.shuffle(C)
        return list(C), [int(perm[0])] * 2, [int(perm[0])] * 2
    C = [int(x) for x in rng.integers(q, size=20)]
    if kind == 'eqq': r = int(rng.integers(q)); return C, [r, r], [r, r]
    if kind == 'eq': r = [int(x) for x in rng.integers(q, size=2)]; return C, r, list(r)
    if kind == 'cross':
        r = [int(x) for x in rng.choice(q, size=2, replace=False)]; return C, r, r[::-1]
    return C, [int(x) for x in rng.integers(q, size=2)], [int(x) for x in rng.integers(q, size=2)]

def res11(rng, kind):
    if kind == 'pairs':    # B is (4, 2^10) with P u P' the class of four: A is (2^11)
        perm = list(rng.permutation(11)); C = [int(perm[k + 1]) for k in range(10) for _ in range(2)]; rng.shuffle(C)
        return list(C), [int(perm[0])] * 2, [int(perm[0])] * 2
    return res7(rng, kind, 11)

def digit25(rng, r5C, r5P, r5Pp, kind):
    """second digits modulo 25 (level 1 at 5): kind ten: a class with ten or more elements in A = C + P gets its elements of A two and
    two on the five digits (more than ten: the rest on one digit), every other class one digit; P' gets the digits of P when the
    pairs are congruent modulo 5; kind rand: random digits, P' as P when congruent"""
    uC = [0] * 20; uP = [0, 0]; uPp = [0, 0]
    if kind == 'rand':
        uC = [int(x) for x in rng.integers(5, size=20)]; uP = [int(x) for x in rng.integers(5, size=2)]
        uPp = list(uP) if sorted(r5P) == sorted(r5Pp) else [int(x) for x in rng.integers(5, size=2)]
        if r5P != r5Pp and sorted(r5P) == sorted(r5Pp): uPp = uP[::-1]
        return uC, uP, uPp
    for c in range(5):
        iC = [k for k in range(20) if r5C[k] == c]; inP = [k for k in range(2) if r5P[k] == c]
        nA = len(iC) + len(inP)
        if nA >= 10:
            base = int(rng.integers(5)); pat = [0, 0, 1, 1, 2, 2, 3, 3, 4, 4] + [base] * (nA - 10)
            if len(inP) == 2:
                # P is one of the pairs
                d = int(rng.integers(5)); pat.remove(d); pat.remove(d); rng.shuffle(pat)
                for k, u in zip(iC, pat): uC[k] = int(u)
                uP = [d, d]
            else:
                rng.shuffle(pat)
                for k, u in zip(iC + [20 + k for k in inP], pat):
                    if k < 20: uC[k] = int(u)
                    else: uP[k - 20] = int(u)
        else:
            d = int(rng.integers(5))
            for k in iC: uC[k] = d
            for k in inP: uP[k] = d
    for k in range(2):
        # P' : the digit of the element of P in the same class if there is one, else the digit of its class in C, else random
        m = [uP[j] for j in range(2) if r5P[j] == r5Pp[k]]
        if sorted(r5P) == sorted(r5Pp): uPp[k] = uP[k] if r5P[k] == r5Pp[k] else uP[1 - k]
        else:
            cc = [uC[j] for j in range(20) if r5C[j] == r5Pp[k]]
            uPp[k] = cc[0] if cc else int(rng.integers(5))
    return uC, uP, uPp

def build(rng, s, kind, sa=None, n3='3', five='5', seven='rec', eleven=None, nh=None):
    """returns (C, P, P', n) or None"""
    pl = place5(rng, s, kind, sa)
    if pl is None: return None
    r5C, r5P, r5Pp = pl
    if nh == 'move':   # one or two elements of C moved to another class modulo 5: B not heavy (checked by the caller)
        for _ in range(int(rng.integers(1, 3))):
            k = int(rng.integers(20)); r5C[k] = int((r5C[k] + rng.integers(1, 5)) % 5)
    elif nh == 'rand':
        r5C = [int(x) for x in rng.integers(5, size=20)]
    mods = []; rC = []; rP = []; rPp = []
    def add(m, c, pp, ppp):
        mods.append(m); rC.append(c); rP.append(pp); rPp.append(ppp)
    if n3 == '3': add(3, [0] * 20, [1, 1], [2, 2])
    elif n3 == '9':      # j0 = 1, the pairs congruent modulo 9 or not, C spread over 0, 3, 6
        t = int(rng.integers(3)); t2 = int(rng.integers(3))
        add(9, [int(3 * x) for x in rng.integers(3, size=20)], [1 + 3 * t, 1 + 3 * t], [2 + 3 * t2, 2 + 3 * t2])
    elif n3 == '9deep':  # j0 = 2: B in one class modulo 3
        add(9, [0] * 20, [3, 3], [6, 6])
    if five == '5': add(5, r5C, r5P, r5Pp)
    elif five in ('25ten', '25rand'):
        uC, uP, uPp = digit25(rng, r5C, r5P, r5Pp, 'ten' if five == '25ten' else 'rand')
        add(25, [a + 5 * u for a, u in zip(r5C, uC)], [a + 5 * u for a, u in zip(r5P, uP)], [a + 5 * u for a, u in zip(r5Pp, uPp)])
    elif five == '25lev2':  # B in one class modulo 5, the list modulo 25 (level 2)
        c0 = int(rng.integers(5)); add(25, [c0 + 5 * a for a in r5C], [c0 + 5 * a for a in r5P], [c0 + 5 * a for a in r5Pp])
    if seven: c, pp, ppp = res7(rng, seven); add(7, c, pp, ppp)
    if eleven: c, pp, ppp = res11(rng, eleven); add(11, c, pp, ppp)
    n = 1
    for m in mods: n *= m
    C = [crt([rC[j][k] for j in range(len(mods))], mods) for k in range(20)]
    P = [crt([rP[j][k] for j in range(len(mods))], mods) for k in range(2)]
    Pp = [crt([rPp[j][k] for j in range(len(mods))], mods) for k in range(2)]
    return C, P, Pp, n

def line(tag, r, C, P, Pp):
    a = r['A']; b = r["A'"]
    extra = ''
    if 'Q' in a:
        extra = ' | S1 %d/%d Q %d bound %d S5 %d (S5\\S1 %d, %d) listA %s' % (a['S1'], b['S1'], a['Q'], a['bound'], a['S5'], a['S5not1'], b['S5not1'], str(a['listA']).replace(' ', ''))
    return 'M %s | n %d j0 %d | B %s | I %s | II %s | S %d S\' %d W %d N\' %d | A: N\' %d A %d Exc %d twice %d | A\': N\' %d A %d Exc %d twice %d%s | Qpairs %d | fails %d | C = %s P = %s P\' = %s' % (
        tag, r['n'], r['j0'], str(r['heavyB']).replace(' ', ''), r['I'], str(r['II']).replace(' ', ''), r['S'], r['Sp'], r['W'], r['Np'],
        a['Np'], a['AA'], a['Exc'], a['twice'], b['Np'], b['AA'], b['Exc'], b['twice'], extra, r['Qpairs'], len(r['fails']), C, P, Pp)

def fam(seed, seconds):
    rng = np.random.default_rng(seed); t0 = time.time(); k = 0; nf = 0
    plan = []
    for s in HEAVY24:
        for sa in sorted(set(s), reverse=True):
            if sa >= 4: plan.append((s, 'in', sa))
        for kind in ('two', 'whole2', 'split1', 'splitdiff', 'same'): plan.append((s, kind, None))
    variants = [dict(seven='rec'), dict(seven='rec', eleven='pairs'), dict(five='25ten', seven='rec'), dict(seven='eq', eleven='eq'),
                dict(five='25lev2', seven='rec'), dict(seven='cross'), dict(n3='9', seven='rec'), dict(n3='9deep', seven='rec'),
                dict(five='25rand', seven='eq'), dict(seven='rec', nh='move'), dict(seven='eq', nh='rand'), dict(five='25ten', seven='eqq'),
                dict(seven='rand')]
    rnd = START
    while time.time() - t0 < seconds:
        var = variants[rnd % len(variants)]; rnd += 1
        order = list(rng.permutation(len(plan)))[:PER]
        for ip in order:
            if time.time() - t0 >= seconds: break
            s, kind, sa = plan[ip]
            b = build(rng, s, kind, sa, **var)
            if b is None: continue
            C, P, Pp, n = b
            try:
                r = check(C, P, Pp, n, '%s/%s' % (kind, var))
            except AssertionError as e:
                print('SKIP %s %s %s: %s' % (s, kind, var, e), flush=True); continue
            k += 1; nf += len(r['fails'])
            print(line('%s %s %s %s' % (str(s).replace(' ', ''), kind, sa, ','.join('%s=%s' % kv for kv in var.items())), r, C, P, Pp), flush=True)
    print('END fam seed %d: multisets counted %d (each over all 16777216 signings, every divisor); failed assertions %d; %.0f s' % (seed, k, nf, time.time() - t0))

def pi1(seed, seconds):
    """P u P' a class of four of a heavy B whose A has a class of ten or more (and, one time in four, any heavy list with a
    class of four): second digits of 5 structured or random, 7 and 11 structured or congruent; for the referee's claim X"""
    rng = np.random.default_rng(seed); t0 = time.time(); k = 0; nf = 0
    big = [s for s in HEAVY24 if 4 in s and max(less(s, s.index(4))) >= 10]; anyl = [s for s in HEAVY24 if 4 in s]
    variants = [dict(five='25ten', seven='rec'), dict(five='25ten', seven='eq', eleven='eq'), dict(five='25rand', seven='rec'),
                dict(five='25ten', seven='eqq'), dict(five='25rand', seven='eq', eleven='eq'), dict(five='25ten', seven='cross'),
                dict(five='25rand', seven='cross', eleven='cross')]
    while time.time() - t0 < seconds:
        s = big[int(rng.integers(len(big)))] if rng.integers(4) else anyl[int(rng.integers(len(anyl)))]
        var = variants[int(rng.integers(len(variants)))]
        b = build(rng, s, 'in', 4, **var)
        C, P, Pp, n = b
        if rng.integers(2):
            # the two elements of P apart modulo 25 (P' follows P): move the second digit of p_2 and of q'
            M = n // 25; sh = 5 * int(rng.integers(1, 5)) * M * pow(M, -1, 25)
            P[1] = (P[1] + sh) % n; Pp[1] = (Pp[1] + sh) % n
        try:
            r = check(C, P, Pp, n, 'pi1/%s' % var)
        except AssertionError as e:
            print('SKIP %s %s: %s' % (s, var, e), flush=True); continue
        k += 1; nf += len(r['fails'])
        print(line('%s pi1 %s' % (str(s).replace(' ', ''), ','.join('%s=%s' % kv for kv in var.items())), r, C, P, Pp), flush=True)
    print('END pi1 seed %d: multisets counted %d (each over all 16777216 signings, every divisor); failed assertions %d; %.0f s' % (seed, k, nf, time.time() - t0))

def objective(r):
    """|S| minus the bound of the placement, or None if neither statement applies"""
    if r['I'] is not None: return r['S'] - 514, 514
    if r['II'] is not None: return r['S'] - r['A']['bound'], r['A']['bound']
    return None

def search(seed, seconds):
    """walks: a heavy start with both pairs inside one class (structured at 7, 11 or 25), then single residues modulo 7, 11
    (or the second digit of 5) of single elements move; the placement modulo 5 and the 3-split stay; kept if |S| - bound does not fall"""
    rng = np.random.default_rng(seed); t0 = time.time(); k = 0; nf = 0; best_all = None
    starts = []
    for s in HEAVY24:
        for sa in sorted(set(s), reverse=True):
            if sa >= 4: starts.append((s, 'in', sa))
        starts.append((s, 'two', None)); starts.append((s, 'split1', None))
    while time.time() - t0 < seconds:
        s, kind, sa = starts[int(rng.integers(len(starts)))]
        var = [dict(seven='rec', eleven='pairs'), dict(five='25ten', seven='rec'), dict(seven='eq', eleven='eq'), dict(five='25ten', seven='eq', eleven='eq')][int(rng.integers(4))]
        b = build(rng, s, kind, sa, **var)
        if b is None: continue
        C, P, Pp, n = b
        r = check(C, P, Pp, n, 'search start'); k += 1; nf += len(r['fails'])
        cur = objective(r)
        if cur is None: continue
        print('START %s %s %s %s: |S| %d bound %d' % (str(s).replace(' ', ''), kind, sa, var, r['S'], cur[1]), flush=True)
        primes = [q for q in (7, 11) if n % q == 0] + ([25] if n % 25 == 0 else [])
        steps = 0
        while steps < 25 and time.time() - t0 < seconds:
            steps += 1
            C2, P2, Pp2 = list(C), list(P), list(Pp)
            q = primes[int(rng.integers(len(primes)))]
            mv = int(rng.integers(3))
            def shift(x, q):
                # change the residue of x modulo q (for 25: the second digit only), all other residues kept
                if q == 25: delta = 5 * int(rng.integers(1, 5)); m = 25
                else: delta = int(rng.integers(1, q)); m = q
                M = n // m; return (x + delta * M * pow(M, -1, m)) % n
            if mv == 0:
                j = int(rng.integers(20)); C2[j] = shift(C2[j], q)
            elif mv == 1:   # move an element of P and the like element of P' together (keeps congruences)
                j = int(rng.integers(2)); d0 = P2[j]; P2[j] = shift(P2[j], q); dl = (P2[j] - d0) % n; Pp2[j] = (Pp2[j] + dl) % n
            else:
                j = int(rng.integers(2)); Pp2[j] = shift(Pp2[j], q)
            try:
                r2 = check(C2, P2, Pp2, n, 'search')
            except AssertionError:
                continue
            k += 1; nf += len(r2['fails'])
            o2 = objective(r2)
            if o2 is None: continue
            if o2[0] >= cur[0]:
                C, P, Pp, cur, r = C2, P2, Pp2, o2, r2
        print('ENDWALK |S| %d bound %d room %d | I %s II %s | twice %d %d | C = %s P = %s P\' = %s' % (r['S'], cur[1], -cur[0], r['I'], str(r['II']).replace(' ', ''), r['A']['twice'], r["A'"]['twice'], C, P, Pp), flush=True)
        if best_all is None or cur[0] > best_all: best_all = cur[0]
    print('END search seed %d: multisets counted %d; failed assertions %d; the least room of |S| against the bound of its placement: %s; %.0f s' % (seed, k, nf, None if best_all is None else -best_all, time.time() - t0))

if __name__ == '__main__':
    mode = sys.argv[1]; seed = int(sys.argv[2]); seconds = float(sys.argv[3])
    START = int(sys.argv[4]) if len(sys.argv) > 4 else 0; PER = int(sys.argv[5]) if len(sys.argv) > 5 else 1000
    if mode == 'fam': fam(seed, seconds)
    elif mode == 'search': search(seed, seconds)
    elif mode == 'pi1': pi1(seed, seconds)
