"""R16b: the lines of part 3 made from the output files (no number of part 3's block is typed by hand).
usage: mkpart3.py > part3lines.md"""
import re, glob, ast
from collections import Counter
tot = 0; fa = Counter(); hy = Counter(); runs = []; cases = {}; largest = {}; lines3 = [0, 0, 0]
for f in sorted(glob.glob('test20-*.out')):
    txt = open(f).read()
    m = re.search(r'^mode (\S+) seed (\d+): multisets counted exactly: (\d+); failures of asserted clauses: (\{.*?\}); failures of hypotheses: (\{.*?\}); seconds (\d+)', txt, re.M)
    if not m: print('- `%s`: NO SUMMARY LINE (the run did not end)' % f); continue
    n = int(m.group(3)); tot += n; fa.update(ast.literal_eval(m.group(4))); hy.update(ast.literal_eval(m.group(5)))
    nfail = len(re.findall(r'^FAIL', txt, re.M)); nhyp = len(re.findall(r'^HYPFAIL', txt, re.M)); nrec = len(re.findall(r'^RECORD', txt, re.M))
    runs.append('%s %s (%s s): %d' % (m.group(1), m.group(2), m.group(6), n)); lines3 = [a + b for a, b in zip(lines3, (nfail, nhyp, nrec))]
    for line in txt.splitlines():
        mm = re.match(r"^   \('(\w+)', \(([\d, ]+)\)\) (\{.*\})$", line)
        if mm:
            key = (mm.group(1), mm.group(2)); d = ast.literal_eval(mm.group(3)); c = cases.setdefault(key, Counter())
            c['count'] += d['count']
            for k, v in d.items():
                if k != 'count': c[k] = max(c[k], v)
        mm = re.match(r"^largest (.*?): (-?\d+) at ", line)
        if mm: largest[mm.group(1)] = max(largest.get(mm.group(1), -10 ** 9), int(mm.group(2)))
        mm = re.match(r"^T18 Lemma N18 \(a\) on A and A' \(asserted as clause N18a\): (\{.*\})$", line)
        if mm:
            for k, v in ast.literal_eval(mm.group(1)).items(): largest['[number] ' + k] = largest.get('[number] ' + k, 0) + v
print('**`test20.py`, all runs together: %d multisets of twenty elements with first split (16,2,2), each counted exactly over all signings; failures of asserted clauses: %s; failures of the hypotheses as each round had them ((HU) and its consequences in rounds two to six, (HS) in the seventh): %s. (HU) and the injectivity DO fail, on multisets that rounds two to six never built: see below.**' % (tot, dict(fa) or 'none', dict(hy) or 'none'))
print('The runs (mode, seed, seconds: multisets; outputs `test20-MODE-SEED.out`): ' + '; '.join(runs) + '. Lines FAIL, HYPFAIL, RECORD in all these outputs together: %d, %d, %d.' % tuple(lines3))
print()
print('By case and by the 3-split of the class of sixteen, over all runs (number of multisets; the largest value met of each piece):')
print()
print('| case | 3-split of C | multisets | Bad \\ F_0 | S | W | X_W | Y | N′(B) | E(B) | S + 4Y + N′(B) |')
print('|---|---|---|---|---|---|---|---|---|---|---|')
for key in sorted(cases, key=lambda k: (k[0], -int(k[1].split(',')[0]))):
    c = cases[key]; print('| %s | (%s) | %d | %d | %d | %d | %d | %d | %d | %d | %d |' % (key[0], key[1].replace(' ', ''), c['count'], c['BAD'], c['S'], c['W'], c['XW'], c['Y'], c['NP'], c['E'], c["S+4Y+N'"]))
bycase = Counter()
for key, c in cases.items(): bycase[key[0]] += c['count']
print()
print('Multisets by case: ' + '; '.join('%s: %d' % (k, v) for k, v in sorted(bycase.items())) + '.')
print()
print('The largest values met, over all runs (the key is the program\'s; a bound in the key is the bound of the statement):')
for k in sorted(largest): print('- %s: %d' % (k, largest[k]))
print()
for f in sorted(glob.glob('test_e20-*.out')):
    txt = open(f).read(); m = re.search(r'^seed (\d+): multisets counted exactly: (\{.*?\}); failures: (\d+); seconds (\d+)', txt, re.M)
    if not m: print('- `%s`: NO SUMMARY LINE' % f); continue
    print('**`test_e20.py`** (`%s`, seed %s, %s s): multisets counted exactly, by kind: %s; failures: %s.' % (f, m.group(1), m.group(4), m.group(2), m.group(3)))
    print('Largest values (E = all of E(B); E7 = bad at a power of 7; EX = the rest): ' + '; '.join('%s: %s' % (mm.group(1), mm.group(2)) for mm in (re.match(r"^largest (.*?): (\d+) at (.*)$", line) for line in txt.splitlines()) if mm) + '.')
print()
tot0 = 0
for f in sorted(glob.glob('fam20-*.out')):
    txt = open(f).read(); m = re.search(r'^multisets counted: (\d+);', txt, re.M); n = int(m.group(1)) if m else 0; tot0 += n
    big = [int(x) for x in re.findall(r"^largest BAD: (\d+)", txt, re.M)]; nn = [int(x) for x in re.findall(r"^largest NPnot44444: (\d+)", txt, re.M)]
    print('- the first exploration `%s`: %d multisets; largest Bad \\ F_0: %s; largest N′(B) outside the structure (4,4,4,4,4): %s; lines RECORD: %d' % (f, n, big[0] if big else '-', nn[0] if nn else '-', len(re.findall(r'^RECORD', txt, re.M))))
print('- the first exploration, all three runs: %d multisets.' % tot0)
# by the structure of 5 of B, from the first exploration on Z_2835 (runs "trade" and "mixed"): counts, no theorems
agg = {}
for f in ('fam20-trade-11.out', 'fam20-mixed-12.out'):
    for line in open(f):
        mm = re.match(r"^   \(\(([\d, ]+)\), \(([\d, ]+)\), (True|False)\) (\{.*\})$", line)
        if mm:
            key = tuple(int(x) for x in mm.group(1).split(',')); d = ast.literal_eval(mm.group(4)); a = agg.setdefault(key, Counter()); a['count'] += d['count']
            for k in ('S', 'NP', 'XW', 'BAD'): a[k] = max(a[k], d[k])
            a['S+NP'] = max(a['S+NP'], d['S'] + d['NP'])        # an upper bound for the largest S + N' of one multiset (the two maxima of one line need not be of one multiset)
print()
print('By the classes of B modulo 5, from the first exploration on Z_2835 (runs "trade" and "mixed"; number of multisets; the largest value met of each piece; "S, N′ together" is the largest sum, over the lines of the program, of the two largest values of a line, an upper bound for what one multiset had):')
print()
print('| classes of B modulo 5 | multisets | S | N′(B) | S, N′ together | X_W | Bad \\ F_0 |')
print('|---|---|---|---|---|---|---|')
others = Counter()
for key in sorted(agg, key=lambda k: -agg[k]['BAD']):
    a = agg[key]
    if len(key) == 5 and all(x % 2 == 0 for x in key): print('| (%s) | %d | %d | %d | %d | %d | %d |' % (','.join(map(str, key)), a['count'], a['S'], a['NP'], a['S+NP'], a['XW'], a['BAD']))
    else:
        others['count'] += a['count']
        for k in ('S', 'NP', 'XW', 'BAD', 'S+NP'): others[k] = max(others[k], a[k])
print('| every other structure met (a class of odd size, or fewer than five classes) | %d | %d | %d | %d | %d | %d |' % (others['count'], others['S'], others['NP'], others['S+NP'], others['XW'], others['BAD']))
print()
import os
if os.path.exists('test_n10.out'):
    print('**`test_n10.py`** (the counts for an odd number of elements at powers of 7 that Lemma E20 uses, from the definition; its lines):')
    for line in open('test_n10.out'):
        if line.strip() and not line.startswith('seconds'): print('- ' + line.strip())
    print()
if os.path.exists('named20.out'):
    recs = []; cur = None
    for line in open('named20.out'):
        if line[:1] != ' ' and line.strip(): cur = [line.strip().split(' [')[0]]; recs.append(cur)
        elif line.startswith('   pieces:'): cur.append(line.strip())
        elif line.startswith('   S inside'): cur.append(line.strip())
    assert len(recs) == 3 and len(set(tuple(r[1:]) for r in recs)) == 1, recs
    print('**`named20.py`** (every piece asserted): %s; the three have the same numbers: %s; %s.' % ('; '.join(r[0] for r in recs), recs[0][1][:330], recs[0][2]))
    print()

for f, head in (('ax.out', "**`ax.py`** (after the report: R16a's A_X and B_X, counted by my programs; its lines):"), ('z1001.out', "**`z1001.py`** (after the report: the referee's multiset with the kinds 11 and 13 together; its lines):"), ('rec2.out', "**`rec2.py`** (after the report: Remark R20' (2+) on the three records; its lines):")):
    if os.path.exists(f):
        print(head)
        for line in open(f):
            if line.strip(): print('- ' + line.strip()[:420])
        print()
