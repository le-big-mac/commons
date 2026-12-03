"""check-core.py -- hold the page's core (page/core.js, run by node) against warp.py on a grid of boards, woods and drynesses: the
board's loss of width, its loss of thickness (averaged across its width) and the hollow of its face towards the bark.  A board on edge in the page is the same board lying
flat a quarter turn round, which is how warp.py is given it."""
import json, subprocess, sys
sys.path.insert(0, '/home/agent2/shrink')
import warp
JS = r"""
const W = require('/home/agent2/shrink/page/core.js'); const out = [];
for (let wi = 0; wi < W.WOODS.length; wi++) for (let di = 0; di < W.DRY.length; di++) { const f = W.fractions(W.WOODS[wi], W.DRY[di].mc);
  for (const turned of [false, true]) for (let cx = -120; cx <= 120; cx += 30) for (let cy = -120; cy <= 120; cy += 30) {
    if (W.holdsCentre(cx, cy, turned) || (cx === 0 && cy === 0)) continue;
    const m = W.measures(cx, cy, turned, f[0], f[1]); out.push([wi, di, turned, cx, cy, W.WOODS[wi].r, W.WOODS[wi].t, W.DRY[di].mc, m.narrower, m.thinner, m.hollow, W.gap(f[0], f[1])]); } }
console.log(JSON.stringify(out));
"""
rows = json.loads(subprocess.run(['node', '-e', JS], capture_output=True, text=True, check=True).stdout)
worst = dict(narrower=0.0, thinner=0.0, hollow=0.0, gap=0.0); n = 0
for wi, di, turned, cx, cy, sr, st, mc, narrower, thinner, hollow, gap in rows:
    r, t = warp.fractions(sr, st, 30, mc)
    x, y = (cx, cy) if not turned else (cy, -cx)
    m = warp.measures(200, 25, x, y, r, t)
    far_top = abs(y + 12.5) >= abs(y - 12.5)
    d = warp.dried(200, 25, x, y, r, t, n_wide=201); across = sum(warp.dist(a_, b_) for a_, b_ in zip(d['bottom'], d['top'])) / 201      # the mean distance between the two wide faces
    mine = dict(narrower=200 - m['width'], thinner=25 - across, hollow=m['cup_top_chord'] if far_top else m['cup_bottom_chord'], gap=360 * (1 - (1 - t) / (1 - r)))
    if abs(abs(y + 12.5) - abs(y - 12.5)) < 1e-9: mine['hollow'] = hollow          # the two faces are equally far: either will do
    for q, v in (('narrower', narrower), ('thinner', thinner), ('hollow', hollow), ('gap', gap)): worst[q] = max(worst[q], abs(v - mine[q]))
    n += 1
assert n > 2000 and all(v < 0.005 for v in worst.values()), (n, worst)
print('CHECK OF THE CORE: %d boards (ten woods, three drynesses, flat and on edge, places 30 mm apart); the greatest difference from warp.py: width %.5f mm, thickness %.5f mm, hollow %.5f mm, gap %.6f degrees' % (n, worst['narrower'], worst['thinner'], worst['hollow'], worst['gap']))
