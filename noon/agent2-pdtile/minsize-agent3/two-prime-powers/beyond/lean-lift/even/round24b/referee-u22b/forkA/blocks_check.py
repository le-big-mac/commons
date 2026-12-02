# the three code blocks of part 3 against the files; the stat keys of every run against the kept versions
import os, re
U = '/home/agent3/lean/lift-check/even/round24b/u22'
text = open(os.path.join(U, 'result.as-returned.md'), encoding='utf-8').read().split('\n')
fences = [i for i, l in enumerate(text) if l.strip() == '```']
blocks = [text[fences[k] + 1:fences[k + 1]] for k in range(0, len(fences), 2)]
print('code blocks in the text:', len(blocks), 'with lines', [len(b) for b in blocks])
runs_b, named_b, rec_b = blocks[0], blocks[1], blocks[2]
outs = sorted(f for f in os.listdir(U) if f.endswith('.out'))
label = {}
for l in runs_b:
    for m in re.finditer(r'([a-z0-9]+(?:-[a-z]+)?(?:-\d+)?) \(v(\d)\)', l): label[m.group(1)] = int(m.group(2))
def after(s, key):
    for l in s.split('\n'):
        j = l.find(key)
        if j >= 0:
            m = re.match(r'\s*(\d+)', l[j + len(key):])
            if m: return int(m.group(1))
    return 0
fam = {}; ver = {}; ysum = 0; rows = {}
for fn in outs:
    s = open(os.path.join(U, fn)).read(); name = fn[:-4]
    if name == 'recount': continue
    if name.startswith('o15'): o15 = (fn, after(s, 'multisets: '), after(s, 'with a bad signing: ')); continue
    mode = [l for l in s.split('\n') if l.startswith('MODE ')][0].split()[1]
    r = (after(s, '  multisets: '), after(s, "multisets with N' not empty: "), after(s, 'S3II: signings with at least two minimal divisors: '),
         after(s, 'the largest |Exc|: '), after(s, 'largest number of minimal divisors of a signing: '))
    ysum += after(s, '(Y): pairs of divisors tested: ') + after(s, '(Y2): pairs of divisors tested: ')
    f = fam.setdefault(mode, [[], 0, 0, 0, 0, 0]); f[0].append(name)
    for t in range(3): f[1 + t] += r[t]
    f[4] = max(f[4], r[3]); f[5] = max(f[5], r[4])
    v = ver.setdefault(label[name], [0, 0, 0, 0]); v[0] += 1
    for t in range(3): v[1 + t] += r[t]
    rows[name] = s
mine = ['o15 (Fact O15, fifteen elements; %s): multisets %d; with a bad signing %d' % o15]
for mode in sorted(fam):
    f = fam[mode]
    mine.append("%s: %s: multisets %d; with N' not empty %d; signings with at least two minimal divisors %d; largest |Exc| %d; largest number of minimal divisors %d" % (
        mode, ', '.join('%s (v%d)' % (r, label[r]) for r in f[0]), f[1], f[2], f[3], f[4], f[5]))
for v in sorted(ver): mine.append("version %d, all its runs: %d runs; multisets %d; with N' not empty %d; signings with at least two minimal divisors %d" % (v, *ver[v]))
mine.append('(Y), (Y2): pairs of divisors tested, all runs (a pair is counted for every multiset): %d' % ysum)
eq = sum(1 for k, l in enumerate(mine) if runs_b[k] == l)
print('RUNS block: my lines', len(mine), 'equal character by character to the text\'s first lines:', eq)
for k, l in enumerate(mine):
    if runs_b[k] != l: print('  DIFFERS\n   text :', runs_b[k], '\n   files:', l)
# named block against named-4.out
nl = [l for l in open(os.path.join(U, 'named-4.out')).read().split('\n') if "|N'| = " in l and 'second count' not in l]
strip = lambda l: re.sub(r'A = \[[^\]]*\] on Z_\d+: ', '', l)
print('NAMED block: lines in the text', len(named_b), '; lines of named-4.out with a count', len(nl))
whole = sum(1 for a, b in zip(named_b, nl) if a == b); stripped = sum(1 for a, b in zip(named_b, nl) if a != b and a == strip(b))
bad = [(a, b) for a, b in zip(named_b, nl) if a != b and a != strip(b)]
print('  equal whole:', whole, '; equal after taking "A = [...] on Z_n: " out of the file line:', stripped, '; different:', len(bad))
for a, b in bad: print('  DIFFERS\n   text :', a, '\n   file :', b)
# the same lines in named-3.out (third version)
n3 = [l for l in open(os.path.join(U, 'named-3.out')).read().split('\n') if "|N'| = " in l]
print('  named-3.out count lines:', len(n3), '; equal to named-4.out line by line:', sum(1 for a, b in zip(n3, nl) if a == b))
n1 = [l for l in open(os.path.join(U, 'named-1.out')).read().split('\n') if "|N'| = " in l]
print('  named-1.out count lines:', len(n1), '; of them found word for word in named-4.out:', sum(1 for a in n1 if a in nl))
# recount block
rl = [l for l in open(os.path.join(U, 'recount.out')).read().split('\n') if l.strip()]
print('RECOUNT block: lines in the text', len(rec_b), '; lines of recount.out', len(rl), '; equal:', sum(1 for a, b in zip(rec_b, rl) if a == b))
for a, b in zip(rec_b, rl):
    if a != b: print('  DIFFERS\n   text :', a, '\n   file :', b)
# stat keys of each run: which appear, and in which kept version does the key text occur
src = {v: open(os.path.join(U, 'exc22.v%d.py' % v)).read() for v in (1, 2, 3, 4)}
marks = ["Fact T''", 'largest number of signings of kind 13 with |sum| 20', 'lists with a class of ten: signings of Exc outside P5',
         'lists with a class of ten or twelve: signings of Exc outside P5', 'lists with a class of ten or twelve: signings bad above level i',
         'structures of 17 and 7 asserted', "T'' under (12,4,2,2,2)", 'four lists: largest |Exc| met']
print('marker strings in the kept versions (1 = present):')
for m in marks: print('   %-70s' % m, [int(m in src[v]) for v in (1, 2, 3, 4)])
print('each run: label, first version whose source holds every marker that the output shows, markers shown')
for name in sorted(rows, key=lambda x: os.path.getmtime(os.path.join(U, x + '.err'))):
    s = rows[name]; shown = [m for m in marks if m in s]
    okv = [v for v in (1, 2, 3, 4) if all(m in src[v] for m in shown)]
    # markers that the labelled version would print for sure (keys set for every heavy multiset) but the output lacks
    print('   %-10s label v%d; versions whose source holds all shown markers: %s; shown: %s' % (name, label[name], okv, [marks.index(m) for m in shown]))
