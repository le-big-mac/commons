"""R1066, after the reports: test of Lemma III1066+ (the first referee's E1) on multisets of the row with N'(X) not empty.
A triple X (five pairs; ten equal signs bad at 5, or at 25 and not at 5), Y, Z (six each) on Z_n, n = 81 * rest, built
around the order v_Y < j_X < v_6 < v_Z with random lay-outs modulo the rest and random changes of the 3-adic residues; the
multiset B = {3x} u {3y + 1} u {3z + 2} on Z_3n has first split (10,6,6) at level 1 and the classes X, Y, Z one level up.
III° of B is counted exactly (pieces66.py); the functions of t_frame.py give the exact alpha, mu, v_Y, v_Z, j of the triple.
ASSERTED for each: III° <= |T| (the row step); III° <= 16992; III° <= U := (bound of T_A) + (bound of T_B) + (sum over O*(X)
of qb_Y(mu) qb_Z(mu)) + n' * (2 qb(v) if exactly one of v_Y, v_Z is below j_X; the term of Remark F' if both are; 0 if none);
and III° <= 16672 + 80 n' if exactly one is below.      usage: t_e1.py SEED SECONDS N"""
import sys, time, random
src = open('t_frame.py').read()
exec(src[:src.index('seed, secs, mode, n = ')])
from pieces66 import pieces
seed, secs, n = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3])
rng = random.Random(seed); t0 = time.time(); rest = n // 81
assert n == 81 * rest and rest % 3 != 0 and rest % 5 == 0
def el(r81, t): return next(b for b in range(r81 % 81, n, 81) if b % rest == t % rest)
def crt_rest(c5, c7):
    return next(t for t in range(rest) if t % (25 if rest % 25 == 0 else 5) == c5 and (rest % 7 != 0 or t % 7 == c7))
P5 = 25 if rest % 25 == 0 else 5
PAT = [(0, 0, 0), (0, 0, 1), (0, 1, 0), (1, 0, 0)]
def six(r81, const_ok=0.3):
    """three pairs with the residues r81 modulo 81; modulo each prime of the rest: constant, or a pattern (a_t = u, a'_t = w, swapped where the pattern says), or random"""
    lay5 = [[0, 0]] * 3; lay7 = [[0, 0]] * 3
    for which in (5, 7):
        r = rng.random()
        if r < const_ok: lay = [[0, 0]] * 3
        elif r < 0.85:
            p = rng.choice(PAT); u, w = rng.sample(range(5 if which == 5 else 7), 2); lay = [[u, w] if p[t] == 0 else [w, u] for t in range(3)]
        else: lay = [[rng.randrange(3), rng.randrange(3)] for t in range(3)]
        if which == 5: lay5 = lay
        else: lay7 = lay
    c0 = rng.randrange(5) if P5 == 25 and rng.random() < 0.5 else 0
    return [el(r81[t], crt_rest((lay5[t][k] * (5 if (P5 == 25 and rng.random() < 0.0) else 1) + 0) % P5 if P5 == 5 else (lay5[t][k] * 5 + c0) % 25, lay7[t][k])) for t in range(3) for k in (0, 1)]
def bounds(X, Y, Z):
    cx, cy, cz = cdata(X, n), cdata(Y, n), cdata(Z, n)
    sx = cx['s']; hY, hZ = bool(cy['O'].any()), bool(cz['O'].any())
    vY = cy['vs'][0] if hY else INF; vZ = cz['vs'][0] if hZ else INF
    jX, jY, jZ, npr = cx['j'], cy['j'], cz['j'], cx['npr']
    alpha = lambda v: int(cx['lev'][v].sum()) if v in cx['lev'] else 0
    qbY = lambda v: 8 if (hY and v >= jY) else 20
    qbZ = lambda v: 8 if (hZ and v >= jZ) else 20
    rA = 2 * alpha(vY) * (qbZ(vY) + (2 if (hZ and vY == vZ) else 0)) if hY else 0
    rB = 2 * alpha(vZ) * qbY(vZ) if hZ else 0
    mu = np.full(len(sx), INF)
    for v in sorted(cx['lev'], reverse=True):
        if v >= jX and v >= 1: mu[cx['lev'][v] & (sx != 0)] = v
    rC = sum(qbY(int(m_)) * qbZ(int(m_)) for m_ in mu[mu < INF])
    ey = hY and vY < jX; ez = hZ and vZ < jX
    if ey and ez: extra, kind = npr * 8 * (qbZ(vY) if vY <= vZ else qbY(vZ)), 'both below'
    elif ey: extra, kind = npr * 2 * qbZ(vY), 'one below'
    elif ez: extra, kind = npr * 2 * qbY(vZ), 'one below'
    else: extra, kind = 0, 'none below'
    return rA + rB + rC + extra, kind, npr
X81S = [[0, 9, 18, 3, 6]] * 6 + [[0, 27, 54, 3, 6], [0, 9, 18, 3, 3], [0, 9, 9, 3, 6], [0, 27, 54, 9, 18], [0, 0, 9, 3, 6]]
S81 = [[0, 1, 2]] * 5 + [[0, 27, 54]] * 5 + [[0, 3, 6], [0, 9, 18], [0, 0, 0], [0, 1, 1], [0, 3, 3]]
cnt = 0; stat = {}; best = {}
while time.time() - t0 < secs:
    x81 = rng.choice(X81S)
    if P5 == 25 and rng.random() < 0.5: tx = [crt_rest((3 + 5 * i) % 25, 0) for i in range(5)]      # ten equal signs bad at 25 and not at 5
    else: tx = [crt_rest(i if P5 == 5 else (i + 5 * rng.randrange(5)) % 25, 0) for i in range(5)]      # bad at 5
    X = sorted(el(a, t) for a, t in zip(x81, tx) for _ in (0, 1))
    if rng.random() < 0.7: y81, z81 = [0, 1, 2], rng.choice([[0, 27, 54]] * 4 + S81)
    else: y81, z81 = rng.choice(S81), rng.choice(S81)
    Y = sorted(six(y81)); Z = sorted(six(z81, const_ok=0.7))
    if rng.random() < 0.2: Y, Z = Z, Y
    r = pieces(3 * n, [(3 * b) % (3 * n) for b in X] + [(3 * b + 1) % (3 * n) for b in Y] + [(3 * b + 2) % (3 * n) for b in Z], verbose=False)
    if r['split'] != (10, 6, 6) or r['j0'] != 1: continue
    U, kind, npr = bounds(X, Y, Z); t, parts, npr2 = run(X, Y, Z, n)
    io = r['IIIo']; cnt += 1
    assert io <= t and io <= 16992 and io <= U, (n, X, Y, Z, io, t, U)
    if kind == 'one below': assert io <= 16672 + 80 * npr, (n, X, Y, Z, io)
    k = (kind, 'N\'(X) not empty' if npr else 'N\'(X) empty')
    st = stat.setdefault(k, [0, 0, 0, 0]); st[0] += 1; st[1] = max(st[1], io); st[2] += (io == U); st[3] = max(st[3], r['III'])
    if io > best.get(k, (-1,))[0]: best[k] = (io, X, Y, Z)
print('E1, seed %d, Z_%d (the multisets on Z_%d): %d multisets with first split (10,6,6); every assertion held' % (seed, n, 3 * n, cnt))
for k in sorted(stat): print('   %s, %s: %d multisets; largest III° %d; III° equal to the bound U in %d; largest III outside F_0 %d' % (k + tuple(stat[k])))
for k in sorted(best):
    if k[0] == 'one below': print('   the triple with the largest III° for "%s, %s": X %s Y %s Z %s' % (k + best[k][1:]))
