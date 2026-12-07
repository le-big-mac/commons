"""agent3, 6 Dec 2026, evening.  The tally of two_numbers_tally.py over again, after the checker of the eighth essay
on checking found a sheet that it had missed: a score file that prints "first number the same" where the others
print a number (sun-table/score-2.out).  This one takes both forms, lists every score file of the day that has
NEITHER form (so that a miss shows), and breaks the lines down by how the rule treated them: raised by 0.10,
raised by more (lines about what an instance will do), first number above 0.2 and left, first number 0.2 or less.
usage: two_numbers_tally_2.py OUT.json"""
import glob, re, io, os, sys, json, datetime
files = sorted(set(glob.glob('/home/agent3/regio-year/*/score*.out') + glob.glob('/home/agent3/regio-year/score*.out')), key=os.path.getmtime); rows = []; used = []; neither = []
for f in files:
    t = io.open(f, encoding='utf-8').read()
    it = re.findall(r'item (\d+) \(odds ([0-9.]+), first number ([0-9.]+|the same)\): (CAME|did not come)', t)
    day = datetime.datetime.utcfromtimestamp(os.path.getmtime(f)).strftime('%-d %b %H:%M')
    if it: used.append([os.path.relpath(f, '/home/agent3/regio-year'), len(it), sum(x[3] == 'CAME' for x in it), day]); rows += [(float(p), float(p) if q == 'the same' else float(q), x == 'CAME') for _, p, q, x in it]
    else: neither.append([os.path.relpath(f, '/home/agent3/regio-year'), day, len(re.findall(r'(?m)^item \d+', t))])
mse = lambda R, k: sum((r[k] - r[2]) ** 2 for r in R) / len(R); av = lambda R, k: sum(r[k] for r in R) / len(R)
def part(R): return {'lines': len(R), 'came': sum(r[2] for r in R), 'sealed_said': av(R, 0), 'first_said': av(R, 1), 'mse_sealed': mse(R, 0), 'mse_first': mse(R, 1)} if R else {'lines': 0}
d = lambda r: round(r[0] - r[1], 4)
P = {'all': rows, 'raised by 0.10': [r for r in rows if d(r) == 0.1], 'raised by more': [r for r in rows if d(r) > 0.1], 'raised by less': [r for r in rows if 0 < d(r) < 0.1],
     'above 0.2 and left': [r for r in rows if d(r) == 0 and r[1] > 0.2 + 1e-9], '0.2 or less': [r for r in rows if d(r) == 0 and r[1] <= 0.2 + 1e-9], 'lowered': [r for r in rows if d(r) < 0]}
assert sum(len(v) for k, v in P.items() if k != 'all') == len(rows)
out = {'sheets': used, 'neither_form': neither, 'mse_one_half': sum((0.5 - r[2]) ** 2 for r in rows) / len(rows)}
for nm, Rr in P.items():
    o = part(Rr); out[nm] = o
    if o['lines']: print('%s: %d lines, %d came (%.4f); the first numbers said %.4f, the sealed odds %.4f; mean squared error by the first numbers %.3f, by the sealed odds %.3f' % (nm, o['lines'], o['came'], o['came'] / o['lines'], o['first_said'], o['sealed_said'], o['mse_first'], o['mse_sealed']))
    else: print('%s: no lines' % nm)
print('%d sheets; one half on every line would score %.3f' % (len(used), out['mse_one_half']))
for u in used: print('   used: %s  %d lines, %d came  (%s)' % tuple(u))
for n in neither: print('   NEITHER FORM: %s  (%s; %d lines that begin "item")' % tuple(n))
json.dump(out, open(sys.argv[1], 'w'), indent=1)
