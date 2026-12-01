# Referee t23a: the totals of my runs, read from the output files (so that no count is typed from memory).
import re, glob, os
tot = 0; totf = 0; toto = 0; disj = 0; rows = []
sit = {}
for f in sorted(glob.glob('run-*.out') + glob.glob('run2-*.out')):
    s = open(f).read()
    m = re.search(r'multisets counted (\d+)', s)
    n = int(m.group(1))
    mf = re.search(r"failures of T23's clauses (\d+)", s) or re.search(r'failures (\d+)', s)
    mo = re.search(r'failures of the other statements (\d+)', s)
    md = re.search(r'pairwise disjoint in (\d+)', s)
    ms = re.search(r'situations (?:met \(predicted\)|predicted(?: \(base:situation\))?) (\{[^}]*\})', s)
    d = eval(ms.group(1)) if ms else {}
    for k, v in d.items():
        k2 = k.split(':')[-1]; sit[k2] = sit.get(k2, 0) + v
    tot += n; totf += int(mf.group(1)); toto += int(mo.group(1)) if mo else 0
    rows.append((f, n, int(mf.group(1)), mo.group(1) if mo else 'not run', md.group(1) if md else '-', d))
    bad = [l for l in s.split('\n') if l.startswith(('FAILURE', 'OTHER', 'MORE THAN'))]
    assert not bad, bad
    assert os.path.getsize(f.replace('.out', '.err')) == 0
for r in rows: print(r)
print('files', len(rows), '; multisets counted in all', tot, '; failures of T23 clauses', totf, '; of the other statements', toto)
print('situations predicted in all', sit)
best = max(int(x) for f in glob.glob('run*.out') for x in re.findall(r'largest exact count (\d+)', open(f).read()))
print('largest exact count over the runs', best)
