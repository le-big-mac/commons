# Second look: Theorem C and the paragraph "Exactness" of Lemma N12, against exact counts (referee's own program).
# usage: rc_second.py named | thmc seed secs | exact seed secs
import sys, time, random
sys.path.insert(0, '/home/agent3/lean/lift-check/even/twelve/referee-t12a')
import numpy as np
from rlib import *
from ra_common import *

mode = sys.argv[1]
t0 = time.time()
stats = {}
def bump(k, v=1):
    stats[k] = stats.get(k, 0) + v
fails = []
def fail(msg, B, n):
    bump('FAILURES')
    if len(fails) < 30:
        fails.append((msg, n, sorted(B)))
    print('FAILURE', msg, n, sorted(B), flush=True)

# ---------- Theorem C
def cond12(B, n, r):
    """(1) and (2) of Theorem C; returns (holds, level i)"""
    if r['sizes'] != (8, 2, 2):
        return False, None
    c8, p1, p2 = r['cls']
    four = [B[i] for i in p1 + p2]
    for i in range(1, vp(n, 5) + 1):
        if len(set(b % 5 ** (i - 1) for b in B)) != 1:
            break
        cl = {}
        for b in B:
            cl[b % 5 ** i] = cl.get(b % 5 ** i, 0) + 1
        if len(cl) == 1:
            continue
        if sorted(cl.values()) == [2, 2, 2, 2, 4] and len(set(b % 5 ** i for b in four)) == 1 and cl[four[0] % 5 ** i] == 4:
            return True, i
        return False, None
    return False, None

def c_of(B, n, r):
    """c: bad signings of C_8 outside F_0(C_8) bad at some divisor modulo which P is congruent and P' is congruent"""
    c8, p1, p2 = r['cls']
    A8 = [B[i] for i in c8]
    S8 = signs(8)
    u = np.zeros(256, dtype=bool)
    for d in divisors(n):
        if (B[p1[0]] - B[p1[1]]) % d == 0 and (B[p2[0]] - B[p2[1]]) % d == 0:
            u |= bad_at(A8, d)
    return int((u & (S8.sum(axis=1) != 0)).sum())

def check_C(B, n):
    r = analyse(B, n)
    total = int(r['bad'].sum())
    ok, i = cond12(B, n, r)
    bump('multisets')
    c = None
    if r['sizes'] == (8, 2, 2):
        c = c_of(B, n, r)
    if ok:
        bump('with (1) and (2)')
        bump('with (1), (2) and c = %d' % c)
        if r['j0'] > 1:
            bump('with (1), (2) and split level above 1')
        if i > 1:
            bump('with (1), (2) and the level i of (2) above 1')
        if total != 1046 + 4 * c:
            fail('Theorem C (a): %d is not 1046 + 4 x %d' % (total, c), B, n)
        # (3): C_8 has 8 bad signings outside its F_0, each bad at such a divisor  <=>  c = 8
    three = ok and c == 8
    if (total == 1078) != three:
        fail('Theorem C (b): total %d, (1),(2) %r, c %r' % (total, ok, c), B, n)
    if total > 1078:
        fail('MORE THAN 1078: %d' % total, B, n)
    if total == 1078:
        bump('with 1078 bad signings')
    return total, ok, c

def build_C(rng, n):
    """(1) and (2) forced; elements 0..7 the eight, 8,9 = P, 10,11 = P'."""
    a, b, c7 = vp(n, 3), vp(n, 5), vp(n, 7)
    j0 = rng.randint(1, a - 1) if rng.random() < 0.8 else a
    u = rng.randrange(3 ** (j0 - 1))
    hi = a - j0
    dig = [0, 1, 2]; rng.shuffle(dig)
    kind = rng.choice(['tree', 'tree', '422', 'seven'])
    # 7-coordinates
    if c7:
        if kind == 'seven':
            p7 = list(range(7)); rng.shuffle(p7)
            lv = rng.randint(1, c7)
            pre = rng.randrange(7 ** (lv - 1))
            d7 = [p7[0], p7[0]] + p7[1:7]
            top = [rng.randrange(7 ** (c7 - lv)) for _ in range(8)]
            r7 = [pre + 7 ** (lv - 1) * d + 7 ** lv * t for d, t in zip(d7, top)]
        else:
            r7 = tree_residues(rng, 8, 7, c7) if rng.random() < 0.6 else [rng.randrange(7 ** c7)] * 8
        r7 += [rng.randrange(7 ** c7) for _ in range(4)]
    # 3-coordinates of the eight above the split level
    if kind == 'seven' and hi >= 1:
        # the pair T at digits 1, 2 and the six single elements at digit 0 of the next level (or a random tree)
        first = [1, 2, 0, 0, 0, 0, 0, 0] if rng.random() < 0.7 else [rng.randrange(3) for _ in range(8)]
        more = tree_residues(rng, 8, 3, hi - 1) if (hi >= 2 and rng.random() < 0.3) else [0] * 8
        h8 = [f + 3 * x for f, x in zip(first, more)]
    elif kind == '422' and hi >= 1:
        first = [0, 0, 0, 0, 1, 1, 2, 2]; rng.shuffle(first)
        more = tree_residues(rng, 8, 3, hi - 1) if (hi >= 2 and rng.random() < 0.4) else [0] * 8
        h8 = [f + 3 * x for f, x in zip(first, more)]
    else:
        h8 = tree_residues(rng, 8, 3, hi) if hi else [0] * 8
    r3 = [u + 3 ** (j0 - 1) * dig[0] + 3 ** j0 * h for h in h8]
    for t in (1, 2):
        h = rng.randrange(3 ** hi)
        h2 = h if rng.random() < 0.7 else rng.randrange(3 ** hi)
        r3 += [u + 3 ** (j0 - 1) * dig[t] + 3 ** j0 * h, u + 3 ** (j0 - 1) * dig[t] + 3 ** j0 * h2]
    # 5-coordinates: (2) at level i
    i = rng.randint(1, b)
    pre = rng.randrange(5 ** (i - 1))
    p5 = list(range(5)); rng.shuffle(p5)
    d5 = [p5[1], p5[1], p5[2], p5[2], p5[3], p5[3], p5[4], p5[4]]
    rng.shuffle(d5)
    d5 += [p5[0]] * 4
    top = [rng.randrange(5 ** (b - i)) if rng.random() < 0.5 else 0 for _ in range(12)]
    r5 = [pre + 5 ** (i - 1) * d + 5 ** i * t for d, t in zip(d5, top)]
    # pairs: equal residues at 5 and 7 in about 7 of 10
    for (x, y) in ((8, 9), (10, 11)):
        if rng.random() < 0.7:
            r5[y] = r5[x]
            if c7:
                r7[y] = r7[x]
    mods, cols = [3 ** a, 5 ** b], [r3, r5]
    if c7:
        mods.append(7 ** c7); cols.append(r7)
    return [crt([col[e] for col in cols], mods) for e in range(12)]

# ---------- Exactness of Lemma N12
def groups_at(A, p, i):
    g = {}
    for b in A:
        g.setdefault(b % p ** (i - 1), {}).setdefault(b % p ** i, []).append(b)
    return g

def shape(A, p, i):
    return sorted(tuple(sorted((len(v) for v in s.values()), reverse=True)) for s in groups_at(A, p, i).values())

def predict_N5(B, n):
    l5 = live_levels(B, n, 5)
    if not l5:
        return 0
    sh = shape(B, 5, l5[0][0])
    if sh == [(4, 2, 2, 2, 2)]:
        return 8
    if sh == sorted([(3, 1, 1, 1, 1), (1, 1, 1, 1, 1)]):
        return 6
    if sh == sorted([(2, 2, 2, 2, 2), (2,)]):
        return 4
    if sh == sorted([(1, 1, 1, 1, 1), (1, 1, 1, 1, 1), (2,)]):
        return 4
    return 0

def predict_N7(B, n, literal):
    """|N_7| as the paragraph "Exactness" says it; literal = as it is worded for (iii), (iv) (no condition that the
    outside elements are one subclass at level l of 7); otherwise with that condition."""
    l5 = live_levels(B, n, 5)
    l7 = live_levels(B, n, 7)
    if not l5 or not l7:
        return 0, None
    i1, l = l5[0][0], l7[0][0]
    q = 5 ** i1
    g7 = groups_at(B, 7, l)
    full = [s for s in g7.values() if len(s) == 7]
    assert len(full) == 1
    G = full[0]
    inG = [b for v in G.values() for b in v]
    out = list(B)
    for b in inG:
        out.remove(b)
    sizes = tuple(sorted((len(v) for v in G.values()), reverse=True))
    singles = [v[0] for v in G.values() if len(v) == 1]
    big = sorted([v for v in G.values() if len(v) > 1], key=len, reverse=True)
    cong = lambda xs: len(set(x % q for x in xs)) == 1
    one7 = lambda xs: len(set(x % 7 ** l for x in xs)) == 1
    if sizes == (6, 1, 1, 1, 1, 1, 1) and not out:
        if not cong(singles):
            return 0, 'i'
        sh = shape(big[0] + [singles[0]], 5, i1)
        if sh == [(3, 1, 1, 1, 1)]:
            return 6, 'i'
        if sh == sorted([(1, 1, 1, 1, 1), (2,)]):
            return 4, 'i'
        return 0, 'i'
    if sizes == (4, 3, 1, 1, 1, 1, 1) and not out:
        b0 = singles[0]
        if not cong(singles) or shape(big[0] + [b0], 5, i1) != [(1, 1, 1, 1, 1)]:
            return 0, 'ii'
        T3 = big[1]
        same = [t for t in T3 if t % q == b0 % q]
        other = [t for t in T3 if t % q != b0 % q]
        if len(same) == 3:
            return 6, 'ii'
        if len(same) == 1 and cong(other):
            return 4, 'ii'
        return 0, 'ii'
    if sizes == (4, 1, 1, 1, 1, 1, 1) and len(out) == 2:
        if cong(singles) and shape(big[0] + [singles[0]], 5, i1) == [(1, 1, 1, 1, 1)] and cong(out) and (literal or one7(out)):
            return 4, 'iii'
        return 0, 'iii'
    if sizes == (1, 1, 1, 1, 1, 1, 1) and len(out) == 5:
        if cong(singles) and shape(out, 5, i1) == [(1, 1, 1, 1, 1)] and (literal or one7(out)):
            return 4, 'iv'
        return 0, 'iv'
    return 0, None

def check_exact(B, n, tag=''):
    S = signs(12)
    F0 = S.sum(axis=1) == 0
    m = n
    while m % 3 == 0:
        m //= 3
    N = np.zeros(4096, dtype=bool)
    masks = {}
    for d in divisors(m):
        if d > 1:
            masks[d] = bad_at(B, d)
            N |= masks[d]
    Np = N & ~F0
    l5 = live_levels(B, n, 5)
    l7 = live_levels(B, n, 7)
    n5 = int((masks[5 ** l5[0][0]] & ~F0).sum()) if l5 else 0
    n7 = 0
    at7 = 0
    if l7:
        l = l7[0][0]
        at7 = int((masks[7 ** l] & ~F0).sum())
        if l5:
            n7 = int((masks[7 ** l * 5 ** l5[0][0]] & ~F0).sum())
    bump('multisets')
    npr = int(Np.sum())
    bump("with |N'| = %d" % npr)
    if at7:
        fail('a signing outside F_0 bad at 7^l alone: %d' % at7, B, n)
    if npr not in (0, 4, 6, 8):
        fail("|N'| = %d" % npr, B, n)
    if npr != n5 + n7 or (n5 and n7):
        fail("N' = %d, N_5 = %d, N_7 = %d" % (npr, n5, n7), B, n)
    p5 = predict_N5(B, n)
    if n5 != p5:
        fail('|N_5| = %d, the paragraph says %d' % (n5, p5), B, n)
    if n5:
        bump('with |N_5| = %d' % n5)
    lit, case = predict_N7(B, n, True)
    cor, _ = predict_N7(B, n, False)
    if case:
        bump('structure (%s) of 7 with |N_7| = %d' % (case, n7))
    if n7 != cor:
        fail('|N_7| = %d, the paragraph WITH "one subclass at level l of 7" says %d (case %s)' % (n7, cor, case), B, n)
    if n7 != lit:
        bump('|N_7| differs from the paragraph AS WORDED, case (%s): counted %d, worded %d' % (case, n7, lit))
        if stats.get('shown', 0) < 4:
            bump('shown')
            print('AS WORDED the paragraph gives %d, the count is %d: case (%s), Z_%d, %r' % (lit, n7, case, n, sorted(B)), flush=True)

def build_N7(rng, n):
    b5 = vp(n, 5)
    kind = rng.choice(['i-a', 'i-b', 'ii', 'iii', 'iv', 'iii-split', 'iv-split'])
    p5 = list(range(5)); rng.shuffle(p5)
    p7 = list(range(7)); rng.shuffle(p7)
    c, c2 = rng.sample(range(7), 2)
    k = rng.randint(1, b5)
    five = lambda d: (d * 5 ** (k - 1) + rng.randrange(5 ** (b5 - k)) * 5 ** k) % 5 ** b5
    seven = lambda d: c + 7 * d
    if kind == 'i-a':
        d7 = [p7[0]] * 6 + p7[1:7]
        d5 = rng.choice([[p5[0], p5[0], p5[1], p5[2], p5[3], p5[4]], [p5[0], p5[0], p5[0], p5[1], p5[2], p5[3]]])
        a = p5[0] if d5[2] == p5[1] else p5[4]
        d5 = d5 + [a] * 6
    elif kind == 'i-b':
        d7 = [p7[0]] * 6 + p7[1:7]
        d5 = [p5[1], p5[2], p5[3], p5[4], p5[1], p5[1]] + [p5[0]] * 6
    elif kind == 'ii':
        d7 = [p7[0]] * 4 + [p7[1]] * 3 + p7[2:7]
        t3 = rng.choice([[p5[0], p5[1], p5[1]], [p5[0], p5[2], p5[2]], [p5[0], p5[0], p5[0]], [p5[0], p5[1], p5[2]], [p5[0], p5[0], p5[1]]])
        d5 = [p5[1], p5[2], p5[3], p5[4]] + t3 + [p5[0]] * 5
    elif kind in ('iii', 'iii-split'):
        d7 = [p7[0]] * 4 + p7[1:7] + [None, None]
        o = rng.randrange(5)
        d5 = [p5[1], p5[2], p5[3], p5[4]] + [p5[0]] * 6 + [o, o]
    else:
        d7 = p7[:] + [None] * 5
        d5 = [p5[0]] * 7 + p5[:]
    outs = [c2 + 7 * p7[0]] * 5
    if kind == 'iii-split':
        outs = [c2 + 7 * p7[0], c2 + 7 * p7[1]]
    if kind == 'iv-split':
        outs = [c2 + 7 * p7[0]] * 3 + [c2 + 7 * p7[1]] * 2
        rng.shuffle(outs)
    it = iter(outs)
    r7 = [(seven(d) if d is not None else next(it)) for d in d7]
    r5 = [five(d) for d in d5]
    if kind == 'i-b' and b5 >= 2:
        g, g2 = rng.sample(range(5), 2)
        q = rng.randrange(5)
        r5 = [g + 5 * p5[1], g + 5 * p5[2], g + 5 * p5[3], g + 5 * p5[4], g2 + 5 * q, g2 + 5 * q] + [g + 5 * p5[0]] * 6
    return kind, [crt([x, y], [5 ** b5, 49]) for x, y in zip(r5, r7)]

if mode == 'named':
    def show(B, n, what):
        total, ok, c = check_C(B, n)
        print('%s %r on Z_%d: bad %d; (1) and (2): %r; c = %r' % (what, sorted(B), n, total, ok, c))
    show([5, 5, 22, 26, 26, 27, 27, 29, 29, 37, 38, 38], 45, 'the example with 1046:')
    show([5, 5, 22, 22, 26, 26, 27, 27, 29, 29, 38, 38], 45, 'the multiset on Z_45:')
    show([48, 132, 172, 180, 180, 186, 219, 225, 230, 234, 266, 298], 315, 'the multiset on Z_315:')
    show([28, 28, 37, 46, 91, 109, 109, 115, 115, 127, 130, 130], 135, 'split level 2:')
    # built for c = 2: (mod 9, mod 5, mod 7); the eight at 0 modulo 3 with ((2,1^6); 0) at 7, the six single elements
    # at 0 modulo 9 and the pair at 3 and 6 modulo 9; four pairs modulo 5; P and P' two equal elements each
    el = [(0, 1, 1), (0, 1, 2), (0, 2, 3), (0, 2, 4), (0, 3, 5), (0, 3, 6), (3, 4, 0), (6, 4, 0), (1, 0, 0), (1, 0, 0), (2, 0, 0), (2, 0, 0)]
    B = [crt(list(e), [9, 5, 7]) for e in el]
    show(B, 315, 'built for c = 2:')
    A8 = B[:8]
    print('   its class of eight: bad signings outside sum 0, by divisor of 315:', {d: int((bad_at(A8, d) & (signs(8).sum(axis=1) != 0)).sum()) for d in divisors(315)})
    # the two sub-cases where the paragraph "Exactness" as worded gives 4 (outside elements not one subclass at level 2 of 7)
    for what, el in (('(iii), the two outside elements in two subclasses:', [(0, 1), (0, 2), (0, 3), (0, 4)] + [(7 * t, 0) for t in range(1, 7)] + [(1, 2), (8, 2)]),
                     ('(iii), the two outside elements one subclass:', [(0, 1), (0, 2), (0, 3), (0, 4)] + [(7 * t, 0) for t in range(1, 7)] + [(1, 2), (1, 2)]),
                     ('(iv), the five outside elements in two subclasses:', [(7 * t, 0) for t in range(7)] + [(1, 0), (1, 1), (1, 2), (8, 3), (8, 4)]),
                     ('(iv), the five outside elements one subclass:', [(7 * t, 0) for t in range(7)] + [(1, 0), (1, 1), (1, 2), (1, 3), (1, 4)])):
        B = [crt([y, x], [5, 49]) for x, y in el]
        S = signs(12); F0 = S.sum(axis=1) == 0
        n7 = int((bad_at(B, 245) & ~F0).sum())
        print('%s %r on Z_245: live levels of 7 %r, of 5 %r; signings outside F_0 bad at 245: %d; the paragraph as worded: %d; with "one subclass": %d' % (
            what, sorted(B), live_levels(B, 245, 7), live_levels(B, 245, 5), n7, predict_N7(B, 245, True)[0], predict_N7(B, 245, False)[0]))
        check_exact(B, 245)
elif mode == 'thmc':
    seed, secs = int(sys.argv[2]), float(sys.argv[3])
    rng = random.Random(seed)
    moduli = [45, 135, 225, 315, 405, 675, 945, 1575, 2835]
    bymod = {}
    while time.time() - t0 < secs:
        n = rng.choice(moduli)
        B = build_C(rng, n)
        if rng.random() < 0.15:
            B[rng.randrange(12)] = rng.randrange(n)
        bymod[n] = bymod.get(n, 0) + 1
        check_C(B, n)
    print('== built for Theorem C ((1) and (2) forced, about 15 in 100 with one residue redrawn), seed %d, by modulus %r' % (seed, dict(sorted(bymod.items()))))
else:
    seed, secs = int(sys.argv[2]), float(sys.argv[3])
    rng = random.Random(seed)
    bymod = {}
    while time.time() - t0 < secs:
        if rng.random() < 0.6:
            n = rng.choice([245, 1225])
            kind, B = build_N7(rng, n)
            if rng.random() < 0.25:
                B[rng.randrange(12)] = rng.randrange(n)
        else:
            n = rng.choice([25, 35, 125, 175, 245, 49, 55, 77, 385, 875, 1225])
            B = tree_multiset(rng, 12, n)
        bymod[n] = bymod.get(n, 0) + 1
        check_exact(B, n)
    print('== the paragraph "Exactness": built for N_7 on Z_245, Z_1225 (6 of 10) and tree-shaped random (4 of 10), seed %d, by modulus %r' % (seed, dict(sorted(bymod.items()))))
for k in sorted(stats):
    if k != 'shown':
        print('  %-90s %d' % (k, stats[k]))
print('  FAILURES:', stats.get('FAILURES', 0), fails[:6])
print('seconds: %d' % (time.time() - t0))
