"""same_bee.py LAYOUT -- is the page's model bee (page/core.js, run by node) the bee of sim.py?  LAYOUT is "line" (two flowers in a line:
a made-up case, allowed before the sheet is sealed), "pentagon" (the first sheet's reading; ONLY after the seal) or "page" (the pentagon
with the start of the page's model bee: the first paper's recipe with the tie shared).  Compares the trips of bees 1 to 200, 40 trips each."""
import json, subprocess, sys
sys.path.insert(0, __file__.rsplit('/', 1)[0]); import sim
lay = sys.argv[1]; P = [(0, 0), (0, 10), (0, 20)] if lay == 'line' else sim.pentagon(); D = sim.dist(P)
if lay == 'page':
    import readings; T = readings.start_2012(D, 'share')          # the page's model bee: the first paper's recipe with the tie shared
else: T = sim.start_square(D)
js = "const B = require('%s/page/core.js'); const P = %s; const D = B.dist(P), T = %s; const out = []; for (let s = 1; s <= 200; s++) out.push(B.bee(s, D, T, 40).map(t => [t.route, Math.round(t.length * 1e6) / 1e6, t.whole])); console.log(JSON.stringify(out));" % (__file__.rsplit('/', 1)[0], json.dumps([list(p) for p in P]), 'B.startShare(D)' if lay == 'page' else 'B.startSquare(D)')
out = json.loads(subprocess.run(['node', '-e', js], capture_output=True, text=True, timeout=300).stdout)
mine = [[[t[0], round(t[1], 6), t[2]] for t in sim.bee(s, D, T, trips=40)] for s in range(1, 201)]
same = sum(1 for a, b in zip(out, mine) if a == b); print('%s: %d of 200 bees have the same 40 trips in the page\'s core and in sim.py' % (lay, same)); sys.exit(0 if same == 200 else 1)
