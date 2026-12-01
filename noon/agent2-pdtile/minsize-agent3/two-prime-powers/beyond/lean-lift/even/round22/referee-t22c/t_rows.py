# Multisets of twenty-two elements from the definition (all 4194304 signings, every divisor), by pieces, against the rows
# (14,6,2), (12,8,2), (10,10,2) of T22's table.  usage: t_rows.py SECONDS SEED STEPS FILE   (FILE: lines "n: a, b, c, ...")
import sys, time, random, numpy as np, refcnt as R, refgen as G
secs, seed, steps, fn = float(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
rnd = random.Random(seed)
ROW = {(14,6,2): dict(E=90090, S=2720, III=29232, row=130248), (12,8,2): dict(E=88704, S=4262, III=26552, row=127724), (10,10,2): dict(E=88200, S=4064, III=28368, row=128838)}
IDX = np.arange(1 << 22)
def pieces(n, B):
    M = G.getmod(n); mk = R.masks(M, B); sg = R.sums(22)
    j, sp = R.split3(B, M.k3)
    out = (mk != 0) & (sg != 0)
    Np = ((mk & M.bits(lambda v: v == 0)) != 0) & (sg != 0)
    II = (mk & M.bits(lambda v: v == j)) != 0; III = ((mk & M.bits(lambda v: v > j)) != 0) & (sg != 0)
    cs = {}
    for i, x in enumerate(B):
        r = x % 3 ** j if j != R.INF else 0
        cs[r] = cs.get(r, 0) + (1 - 2 * ((IDX >> i) & 1)).astype(np.int8)
    v = list(cs.values())
    if len(v) == 3: E = (v[0] == v[1]) & (v[1] == v[2]) & (v[0] != 0)
    else: E = np.zeros(1 << 22, dtype=bool)
    assert not np.any(E & ~II), ('E not in II', n, B)
    assert not np.any(out & ~(Np | II | III)), ('(R0)', n, B)
    S = II & (sg != 0) & ~E
    assert int((sg == 0).sum()) == 705432 and not np.any((sg == 0) & (mk == 0))
    return dict(sp=sp, j=j, out=int(out.sum()), Np=int(Np.sum()), E=int(E.sum()), S=int(S.sum()), III=int(III.sum()))
nc = 0; t0 = time.time(); best = {}; top = (0, None)
def count(n, B):
    global nc, top
    P = pieces(n, B); nc += 1
    assert P['Np'] <= 8206, ('N22', n, B, P)
    assert P['out'] + 705432 <= 836930, ('ABOVE THE RECORD', n, B, P)
    if P['sp'] in ROW:
        r = ROW[P['sp']]
        assert P['E'] == r['E'] and P['S'] <= r['S'] and P['III'] <= r['III'] and P['out'] <= r['row'], ('ROW EXCEEDED', n, B, P)
        for key in ('out', 'III', 'S', 'Np'):
            if P[key] > best.get((P['sp'], key), (-1,))[0]: best[(P['sp'], key)] = (P[key], n, B, P)
    if P['out'] > top[0]: top = (P['out'], n, B, P)
    return P
starts = []
for line in open(fn):
    if ':' in line and not line.startswith('#'):
        a, c = line.split(':'); starts.append((int(a), sorted(int(x) for x in c.replace('[', '').replace(']', '').split(','))))
for n, B in starts:
    assert len(B) == 22
    P = count(n, B); print("start Z_%d %s: first split %s at level %s: outside F_0 %d (bad %d); N' %d, equal sums %d, II other %d, III outside F_0 %d" % (n, B, P['sp'], P['j'], P['out'], P['out'] + 705432, P['Np'], P['E'], P['S'], P['III']), flush=True)
si = 0
while time.time() - t0 < secs and steps > 0 and starts:
    n, B = starts[si % len(starts)]; si += 1
    P = count(n, B); cur = P['out']; sp0 = P['sp']
    for _ in range(steps):
        if time.time() - t0 > secs: break
        B2 = G.move(rnd, B, n); P2 = count(n, B2)
        if P2['sp'] == sp0 and P2['out'] >= cur: B, cur = B2, P2['out']
print("%d counts of multisets of twenty-two elements from the definition in %.0f seconds; no assertion failed; the largest number outside F_0 met: %d (bad %d) at Z_%d %s %s" % (nc, time.time() - t0, top[0], top[0] + 705432, top[1], top[2], top[3]))
for sp in ROW:
    for key in ('out', 'III', 'S', 'Np'):
        if (sp, key) in best:
            v, n, B, P = best[(sp, key)]; print("  %s: largest %s met %d (column %s) at Z_%d %s  pieces %s" % (sp, key, v, {'out': ROW[sp]['row'], 'III': ROW[sp]['III'], 'S': ROW[sp]['S'], 'Np': 8206}[key], n, B, P))
