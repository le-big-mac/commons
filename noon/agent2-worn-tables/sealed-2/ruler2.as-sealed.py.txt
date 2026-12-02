"""ruler2.py PLAN TABLES ITEMSROOT SETFILE CANDS DRAWS OUTDIR -- the SECOND sheet's lines (score2.py, with the mended analysis) scored on made-up tones
from each rival rule (made-up.py), DRAWS times each, every copy counted as confirmed: for each rule and line, in how many draws the line HELD."""
import os, subprocess, sys
here = os.path.dirname(os.path.abspath(__file__)); py = [sys.executable, '-I']
plan, tables, root, setf, cands, draws, outdir = sys.argv[1:8]; draws = int(draws); os.makedirs(outdir, exist_ok=True)
empty = os.path.join(outdir, 'no-anchors.csv'); open(empty, 'w').write('identifier,leaves\n'); res = {}
for world in ('none', 'use', 'front', 'heads', 'line', 'flip'):
    tally = None
    for s in range(draws):
        t = os.path.join(outdir, 'tones-%s-%d.csv' % (world, s))
        subprocess.run(py + [os.path.join(here, 'made-up.py'), plan, tables, world, str(2000 + s), t, setf], check=True)
        o = subprocess.run(py + [os.path.join(here, 'score2.py'), t, tables, root, setf, cands, empty, setf, 'quiet'], check=True, capture_output=True, text=True).stdout.strip()
        v = o.split(': ')[1].split(); tally = [[0, 0, 0] for _ in v] if tally is None else tally
        for i, x in enumerate(v): tally[i]['HFN'.index(x)] += 1
        os.remove(t)
    res[world] = tally
print('in how many of %d made-up draws each line HELD (and, after the stroke, was not scorable)' % draws)
print('rule    ' + ' '.join('line%d ' % (i + 1) for i in range(len(tally))))
for world, tally in res.items(): print('%-7s ' % world + ' '.join('%2d/%-2d ' % (t[0], t[2]) for t in tally))
