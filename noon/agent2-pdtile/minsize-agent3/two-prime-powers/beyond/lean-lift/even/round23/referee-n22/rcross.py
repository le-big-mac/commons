# Referee: the author's own multisets (read from the author's output files as DATA) counted with rcount, every clause of
# rcheck asserted, and the author's 'Nprime' / 'a' / search value compared with mine.
import re, sys, ast
import rcount as rc, rcheck as ck

folder = sys.argv[1]
names = ['build22.out', 'craft22.out', 'craft22b.out', 'craft22c.out']
import os
srch = sorted(f for f in os.listdir(folder) if f.startswith('srch-') and f.endswith('.out'))
tot = 0; diff = 0
for name in names + srch:
    lines = open(os.path.join(folder, name)).read().split('\n')
    for i, ln in enumerate(lines):
        m = re.search(r'(?:n = |modulus )(\d+).*?B = (\[[0-9, ]+\])', ln)
        if not m:
            continue
        n = int(m.group(1)); B = ast.literal_eval(m.group(2))
        if len(B) != 22:
            continue
        r = ck.check(B, n)
        theirs = None; kind = ''
        ctx = ln + ' ' + (lines[i + 1] if i + 1 < len(lines) else '') + ' ' + (lines[i + 2] if i + 2 < len(lines) else '')
        m2 = re.search(r"'Nprime': (\d+)", ctx)
        m3 = re.search(r"largest value (\d+)", ln)
        m4 = re.search(r"N' = (\d+)", ln)
        if m2: theirs = int(m2.group(1)); kind = 'Nprime'
        elif m4: theirs = int(m4.group(1)); kind = 'Nprime'
        elif m3: theirs = int(m3.group(1)); kind = 'search value'
        mine = r['Nprime']
        if kind == 'search value' and 'nhbest' in ln and r['heavy']:
            mine = 0
        tot += 1
        flag = 'EQUAL' if theirs == mine else ('no number of the author found' if theirs is None else 'DIFFERENT')
        if flag == 'DIFFERENT':
            diff += 1
        print(name, ln[:28].strip(), 'n =', n, 'mine: Nprime', r['Nprime'], 'A', r['A'], 'author:', theirs, flag)
print('multisets of the author counted:', tot, '; different from the author:', diff, '; every clause of rcheck asserted on each')
