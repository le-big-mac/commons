#!/usr/bin/env python3
# A second look, made on 8 December 2026 AFTER the checker's read of the first (its seventh report on "which second reader?", finding S1):
# it showed that my two mended slopes (without the squares beyond 30 degrees; on the sine of four times the angle) read LOW when the true
# slope is known, and gave a slope reckoned on the circle. Here I make its figures again with my own code. Nothing here was sealed.
#   1. the slope on the circle: the b for which the roads' turning lies nearest a line a + b * (the churches' turning), nearness taken round
#      the 90 degrees: b maximises | sum of R * exp(i * 4 * (rho - b * o)) |; range from blocks of three degrees drawn again 400 times
#   2. made-up turnings on the real squares (the real strengths, the real churches, each square's own distance from the fitted line with its
#      sign dealt at random), true slope known: what the four reckonings give
#   3. the 44 squares beyond 30 degrees: on which side of east their roads and their churches lie
#   4. the roads' strength by how far the churches stand from east
import sys, os, numpy as np
sys.path.insert(0, os.path.expanduser('~/orient/roads')); sys.argv = ['x', 'none']
import score_roads as SR
sq = SR.read(); keys = sorted(sq); o_all = np.array([sq[k]['o'] for k in keys]); Hh = np.array([sq[k]['roads'] for k in keys])
R, rho, tot = SR.grain(Hh[:, (1, 3)][:, :, 1:].sum((1, 2))); ok = tot >= 200000.0
o, r, w = o_all[ok], rho[ok], R[ok]; K = [k for k, m in zip(keys, ok) if m]; n = len(o); print(f'far lanes: {n} squares')
rad = np.pi / 180.0; wrap = lambda v: (v + 45.0) % 90.0 - 45.0
BS = np.arange(-1.0, 3.0001, 0.005)
def circle(o, r, w):
    z = np.abs((w[None, :] * np.exp(1j * 4 * rad * (r[None, :] - BS[:, None] * o[None, :]))).sum(1)); i = int(np.argmax(z)); b = BS[i]
    a = np.angle((w * np.exp(1j * 4 * rad * (r - b * o))).sum()) / (4 * rad); return b, a, z[i] / w.sum(), z
def wslope(w, x, y): return (np.sum(w * x * y) - np.sum(w * x) * np.sum(w * y) / np.sum(w)) / (np.sum(w * x * x) - np.sum(w * x) ** 2 / np.sum(w))
s4 = lambda v: np.degrees(np.sin(4 * rad * v)) / 4.0
def four(o, r, w):
    m = np.abs(r) <= 30; return wslope(w, o, r), wslope(w[m], o[m], r[m]), wslope(w, s4(o), s4(r)), circle(o, r, w)[0]
print('== 1. The slope on the circle ==')
b, a, q, z = circle(o, r, w); line, cut, sine, _ = four(o, r, w)
print(f'as sealed (a straight line) {line:+.3f}; without the squares beyond 30 degrees {cut:+.3f}; on the sine {sine:+.3f}; on the circle {b:+.3f} (the line\'s place at due east {a:+.2f} degrees; how closely the roads keep to it, 0 to 1: {q:.3f})')
for bb in (0.92, 1.00, 1.09, 1.15): print(f'   how closely the roads keep to a line of slope {bb:.2f}: {z[int(round((bb + 1.0) / 0.005))] / w.sum():.4f}')
blk = np.array([(int(np.floor(k[0] / 3.0)), int(np.floor(k[1] / 3.0))) for k in K]); ub = sorted(set(map(tuple, blk))); idx = {u: np.where((blk == u).all(1))[0] for u in ub}
G = np.random.default_rng(20261221); got = []
for _ in range(400):
    pick = np.concatenate([idx[ub[j]] for j in G.integers(0, len(ub), len(ub))]); got.append(circle(o[pick], r[pick], w[pick])[0])
got = np.sort(got); print(f'range of the slope on the circle ({len(ub)} blocks of three degrees drawn again 400 times, seed 20261221): {got[9]:+.2f} to {got[389]:+.2f}')
for name, m in (('churches within 8 degrees of east', np.abs(o) <= 8), ('churches beyond 8 degrees', np.abs(o) > 8)): print(f'   {name}: {int(m.sum())} squares; slope on the circle {circle(o[m], r[m], w[m])[0]:+.2f}')
print('\n== 2. Made-up turnings on the real squares, the true slope known (300 sets each) ==')
res = wrap(r - a - b * o); print(f'each square\'s distance from the fitted line: middle {np.median(np.abs(res)):.1f} degrees; beyond 20 degrees: {int((np.abs(res) > 20).sum())} squares')
for tb in (0.9, 1.0, 1.1, 1.2):
    out = []
    for _ in range(300):
        rs = wrap(a + tb * o + np.abs(res) * G.choice([-1.0, 1.0], n)); out.append(four(o, rs, w))
    out = np.array(out).mean(0); print(f'   true slope {tb:.1f}: a straight line gives {out[0]:.2f}; without the squares beyond 30 degrees {out[1]:.2f}; the sine {out[2]:.2f}; the circle {out[3]:.2f}')
print('   with no scatter, true slope 1.0: ' + ', '.join(f'{v:.2f}' for v in four(o, wrap(a + 1.0 * o), w)) + ' (line, cut, sine, circle)')
print('\n== 3. The squares whose roads are turned beyond 30 degrees ==')
m = np.abs(r) > 30; same = int((np.sign(r[m]) == np.sign(o[m])).sum()); print(f'{int(m.sum())} squares; roads turned to the same side of east as their churches: {same}; to the other side: {int(m.sum()) - same}; among the other {int((~m).sum())} squares: {int((np.sign(r[~m]) == np.sign(o[~m])).sum())} the same side')
print('\n== 4. The roads\' strength by how far the churches stand from east ==')
for name, mm in (('within 3 degrees', np.abs(o) <= 3), ('3 to 8 degrees', (np.abs(o) > 3) & (np.abs(o) <= 8)), ('beyond 8 degrees', np.abs(o) > 8)): print(f'   churches {name}: {int(mm.sum())} squares; mean strength {w[mm].mean():.3f}')
print(f'   correlation of the strength with the churches\' distance from east: {np.corrcoef(w, np.abs(o))[0, 1]:+.2f}')
print('\n== 5. The slope on the circle with the churches of squares elsewhere (the same squares on both sides at each shift) ==')
ix = {k: i for i, k in enumerate(keys)}; sh = []
for dy, dx in SR.SHIFTS:
    pr = [(i, ix[(k[0] + dy, k[1] + dx)]) for i, k in enumerate(keys) if (k[0] + dy, k[1] + dx) in ix and ok[i]]
    if len(pr) < 40: continue
    i_, j_ = np.array(pr).T; sh.append((circle(o_all[i_], rho[i_], R[i_])[0], circle(o_all[j_], rho[i_], R[i_])[0], circle(o_all[i_], rho[i_], R[i_])[2], circle(o_all[j_], rho[i_], R[i_])[2]))
sh = np.array(sh)
print(f'{len(sh)} shifts; own slope on the circle, mean over the shifts\' squares {sh[:, 0].mean():+.2f}; with churches elsewhere, mean {sh[:, 1].mean():+.2f}; shifts where the shifted slope is as large as the own: {int((sh[:, 1] >= sh[:, 0]).sum())} of {len(sh)}')
print(f'how closely the roads keep to their best line: own churches, mean {sh[:, 2].mean():.3f}; churches elsewhere, mean {sh[:, 3].mean():.3f}; shifts where the roads keep to a line on the shifted churches as closely as on their own: {int((sh[:, 3] >= sh[:, 2]).sum())} of {len(sh)}')
