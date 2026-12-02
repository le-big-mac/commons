"""ruler.py PLAN.csv TABLES.csv SETFILE DRAWS OUTDIR -- the sheet's lines scored on made-up tones from each rival rule, DRAWS times each: for each
rule and line, in how many draws the line HELD.  (The made-up copies carry no 'pilot' mark: the set file says which copies count.)"""
import csv, os, subprocess, sys
here = os.path.dirname(os.path.abspath(__file__)); py = [sys.executable, '-I']
plan, tables, setfile, draws, outdir = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]), sys.argv[5]
os.makedirs(outdir, exist_ok=True)
# a copy of the tables without pilot marks, so that the made-up copies all count
tb = os.path.join(outdir, 'tables-unmarked.csv')
rows = list(csv.DictReader(open(tables)))
with open(tb, 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=rows[0].keys()); w.writeheader()
    for r in rows: r['pilot'] = ''; w.writerow(r)
names = None; res = {}
for world in ('none', 'use', 'front', 'heads', 'line', 'both', 'flip'):
    tally = None
    for s in range(draws):
        t, c = os.path.join(outdir, 'tones-%s-%d.csv' % (world, s)), os.path.join(outdir, 'copies-%s-%d.csv' % (world, s))
        subprocess.run(py + [os.path.join(here, 'made-up.py'), plan, tb, world, str(1000 + s), t] + ([setfile] if setfile != '-' else []), check=True)
        subprocess.run(py + [os.path.join(here, 'analysis.py'), t, tb, c], check=True, stdout=subprocess.DEVNULL)
        o = subprocess.run(py + [os.path.join(here, 'score1.py'), c] + ([setfile] if setfile != '-' else []) + ['quiet'], check=True, capture_output=True, text=True).stdout.strip()
        v = o.split(': ')[1].split()
        tally = [[0, 0, 0] for _ in v] if tally is None else tally
        for i, x in enumerate(v): tally[i]['HFN'.index(x)] += 1
        os.remove(t)
    res[world] = tally
print('in how many of %d made-up draws each line HELD (and, after the stroke, was not scorable)' % draws)
print('rule    ' + ' '.join('line%d ' % (i + 1) for i in range(len(tally))))
for world, tally in res.items(): print('%-7s ' % world + ' '.join('%2d/%-2d ' % (t[0], t[2]) for t in tally))
