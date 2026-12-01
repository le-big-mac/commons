"""R18b: writes the machine-made pieces of part 3 from the outputs of the test runs (no number of part 3 is typed by
hand): part3named.md, part3lines.md, part3z.md, part3b.md (from the template part3b.tmpl.md), and two side files that
the text names: largest-values.md (every key of the programs with the largest value met) and asserted-counts.md (how
often each clause was asserted)."""
import glob, re
from collections import Counter, defaultdict

runs = sorted(glob.glob('test22-*.out')) + sorted(glob.glob('test22b-*.out')) + sorted(glob.glob('named*.out'))
tot = 0
STAT = Counter()
MAXV = {}
TABLE = defaultdict(dict)
bad_lines = Counter()
perrun = []
for f in runs:
    for line in open(f, encoding='utf-8'):
        line = line.rstrip('\n')
        if line.startswith('FAIL'):
            bad_lines['FAIL'] += 1
        elif line.startswith('HYPFAIL'):
            bad_lines['HYPFAIL'] += 1
        elif line.startswith('RECORD'):
            bad_lines['RECORD'] += 1
        elif line.startswith('SUMMARY'):
            mm = re.match(r'SUMMARY mode (\S+) seed (\d+) seconds (\d+): multisets (\d+), failures of asserted clauses (\d+)', line)
            perrun.append((f, mm.group(1), int(mm.group(2)), int(mm.group(3)), int(mm.group(4)), int(mm.group(5))))
            tot += int(mm.group(4))
        elif line.startswith('STAT '):
            k, v = line[5:].rsplit(': ', 1)
            STAT[k] += int(v)
        elif line.startswith('MAX '):
            k, v = line[4:].rsplit(': ', 1)
            v = int(v)
            if k.startswith('TABLE|'):
                _, key, nm = k.split('|')
                TABLE[key][nm] = max(TABLE[key].get(nm, -10 ** 9), v)
            else:
                MAXV[k] = max(MAXV.get(k, -10 ** 9), v)
assert len(perrun) == len(runs), (len(perrun), len(runs))
out = []
out.append('**`test22.py` (first round) and `test22b.py` (second round on, the named multisets among them), all runs together: %d multisets of twenty-two elements with first split (18,2,2), each counted exactly over all 4194304 signings; lines FAIL (an asserted clause fails): %d; lines HYPFAIL ((H) fails outside the six lists): %d; lines RECORD (more than 131498 outside sum 0): %d.**' % (tot, bad_lines['FAIL'], bad_lines['HYPFAIL'], bad_lines['RECORD']))
out.append('')
out.append('The runs (output file: mode, seed, seconds: multisets): ' + '; '.join('`%s`: %s, %d, %d s: %d' % r[:5] for r in perrun) + '. Failures of asserted clauses in each: ' + ', '.join(str(r[5]) for r in perrun) + '.')
out.append('')
out.append('By case and by the 3-split of the class of eighteen, over all runs (number of multisets; the largest value met of each piece; a, b, c, d are the cases of the list (6,4,4,4,4): P ∪ P′ a class of four; in the class of six; P and P′ in two classes; a pair over two classes; I4, I6, I8, II, split are the cases of Lemma S22 for the five other lists with sizes at most 8, all five lists together; "other" is every other multiset, and in the first round, whose program knew only the list (6,4,4,4,4), also the five other lists):')
out.append('')
out.append('| case | 3-split of C | multisets | Bad \\ F_0 | S | W | X_W | Z(C) | Y(C) | N′(B) | E(B) |')
out.append('|---|---|---|---|---|---|---|---|---|---|---|')
def keyf(k):
    mm = re.match(r'case (\S+), C \(([0-9, ]+)\)', k)
    return (mm.group(1), tuple(-int(x) for x in mm.group(2).replace(' ', '').split(',') if x))
for key in sorted(TABLE, key=keyf):
    mm = re.match(r'case (\S+), C (\(.*\))', key)
    cnt = STAT.get('case %s, 3-split of C %s' % (mm.group(1), mm.group(2)), 0)
    t = TABLE[key]
    out.append('| %s | %s | %d | %d | %d | %d | %d | %d | %d | %d | %d |' % (mm.group(1), mm.group(2).replace(' ', ''), cnt, t['BAD'], t['S'], t['W'], t['XW'], t['ZC'], t['YC'], t['NP'], t['E']))
out.append('')
out.append('Multisets by case: ' + '; '.join('%s: %d' % (k[5:], v) for k, v in sorted(STAT.items()) if k.startswith('case ') and ',' not in k) + '.')
out.append('')
sp = ['%s: %d' % (k[9:], STAT[k]) for k in sorted(STAT) if k.startswith('[number]')]
out.append('Numbers of multisets of special kinds (over all runs): ' + '; '.join(sp) + '.')
hy = ['%s: %d multisets' % (k[4:], STAT[k]) for k in sorted(STAT) if k.startswith('hyp ')]
out.append('')
out.append('The hypothesis tested apart (the key keeps the first round\'s name: there (H) was tested on every multiset that is not one full group (6,4,4,4,4), from the second round on only on those outside the six lists): ' + '; '.join(hy) + '.')
out.append('')
out.append('The largest value met of every key of the programs is in `largest-values.md` (%d keys), and how often each clause was asserted in `asserted-counts.md` (%d clauses; the least number of times a clause that was reached at all was asserted is in that file); both are written by `mkpart3.py` from the outputs. The constants that matter are in the table "clause by clause" below.' % (len(MAXV), sum(1 for k in STAT if k.startswith('asserted '))))
out.append('')
open('largest-values.md', 'w', encoding='utf-8').write('\n'.join('- %s: %d' % (k, MAXV[k]) for k in sorted(MAXV)) + '\n')
ac = ['| clause (the program\'s name) | times asserted |', '|---|---|'] + ['| %s | %d |' % (k[9:].replace('|', '\\|'), STAT[k]) for k in sorted(STAT) if k.startswith('asserted ')]
open('asserted-counts.md', 'w', encoding='utf-8').write('\n'.join(ac) + '\n')
# test_k20
for f in sorted(glob.glob('test_k20-*.out')):
    out.append('**`test_k20.py`** (`%s`; its lines, but for the counts by kind of builder and of assertions, which are in the file):' % f)
    for line in open(f, encoding='utf-8'):
        line = line.rstrip('\n')
        if line.startswith('STAT asserted') or line.startswith('STAT kind'):
            continue
        out.append('- ' + line)
    out.append('')
out.append('**`rows1418.py`** (%d lines of output, `rows1418.out`): the 37 rows of T18\'s table and the 24 rows of T14\'s, read from the texts, with every number of Lemma W22 and Fact Z14 asserted (the bounds of the 33 other rows, the bases and caps of the four rows, 8604, the numbers under (ν), 570 and 596 for fourteen elements).' % sum(1 for _ in open('rows1418.out', encoding='utf-8')))
out.append('')
out.append('')
tl = [l.rstrip('\n') for l in open('tables22.out', encoding='utf-8')]
i0 = [i for i, l in enumerate(tl) if l.startswith('the numbers of Theorem R22')][0]
out.append('**`tables22.py`** (the arithmetic; every number that a statement names is asserted; `tables22.out` has all its lines: pure(s) and Q(s, a) for the six lists, Li(u) and Lh(u) for the %d lists of sizes with two odd classes; here the six lines with the numbers of Theorem R22):' % sum(1 for l in tl if ' from (' in l))
out.append('')
out.append('```')
i1 = [i for i, l in enumerate(tl) if l.strip() == ''][0]
pass
pass
out += [l for l in tl if 'Bad minus F_0 <=' in l]
out.append('```')
out.append('')
open('part3lines.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('part3lines.md written: %d lines; multisets %d; FAIL %d HYPFAIL %d RECORD %d' % (len(out), tot, bad_lines['FAIL'], bad_lines['HYPFAIL'], bad_lines['RECORD']))

# ---- the clause table: tokens {{MAX:key}} and {{STAT:key}} of the template are replaced by the merged values
tmpl = open('part3b.tmpl.md', encoding='utf-8').read()
missing = []
def sub(m):
    kind, key = m.group(1), m.group(2)
    d = MAXV if kind == 'MAX' else STAT
    if key not in d:
        if kind == 'STAT':
            return '0'
        missing.append(key)
        return '(not met in any run)'
    return str(d[key])
txt = re.sub(r'\{\{(MAX|STAT):(.*?)\}\}', sub, tmpl)
open('part3b.md', 'w', encoding='utf-8').write(txt)
print('part3b.md written; keys without a value: %d' % len(missing))
for k in missing:
    print('   no value for: ' + k)
# ---- named lines
named = []
for f in sorted(glob.glob('named*.out')):
    for line in open(f, encoding='utf-8'):
        if line.startswith('record ') or line.startswith('NAMED8') or line.startswith('SUMMARY'):
            named.append('- `%s`: %s' % (f, line.rstrip('\n')))
open('part3named.md', 'w', encoding='utf-8').write('**The named multisets** (`test22b.py named`: the brief\'s eleven pairs on Z_93555, every clause asserted; `test22b.py named8`: the same eleven pairs with one pair of the class of eighteen moved, modulo 5, into the class of six or into another class of four; their lines):\n' + '\n'.join(named) + '\n\n')
print('part3named.md written: %d lines' % len(named))
# ---- test_z18.py
zl = []
for f in sorted(glob.glob('test_z18-*.out')):
    zl.append('**`test_z18.py`** (`%s`; multisets of eighteen or of fourteen elements alone; its lines, but for the counts by 3-split and of assertions, which are in the file):' % f)
    for line in open(f, encoding='utf-8'):
        if line.startswith('STAT 3-split') or line.startswith('STAT asserted'):
            continue
        zl.append('- ' + line.rstrip('\n'))
    zl.append('')
open('part3z.md', 'w', encoding='utf-8').write('\n'.join(zl) + '\n')
print('part3z.md written: %d lines' % len(zl))

# ---- the second count
sc = [l.rstrip('\n') for l in open('second_count.out', encoding='utf-8')]
open('part3named.md', 'a', encoding='utf-8').write('**`second_count.py`** (the two multisets whose counts the text calls attained, counted a second time by `cnt22.py` of N22\'s author, a program that shares no code with `exactn.py`; its lines):\n' + '\n'.join('- ' + l for l in sc) + '\n\n')
print('second count: %d lines' % len(sc))
