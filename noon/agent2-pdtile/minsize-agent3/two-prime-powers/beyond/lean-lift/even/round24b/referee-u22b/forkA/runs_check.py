# my own recomputation of the block "The runs" of part 3 from the *.out files (not summ.py), and comparison with the text
import os, re, sys
U = '/home/agent3/lean/lift-check/even/round24b/u22'
text = open(os.path.join(U, 'result.as-returned.md'), encoding='utf-8').read().split('\n')
# the block: first ``` after "**The runs**"
i0 = next(i for i, l in enumerate(text) if l.startswith('**The runs**'))
a = next(i for i in range(i0, len(text)) if text[i].strip() == '```')
b = next(i for i in range(a + 1, len(text)) if text[i].strip() == '```')
block = text[a + 1:b]
outs = sorted(f for f in os.listdir(U) if f.endswith('.out'))
print('output files:', len(outs))
def first_int(s, key):
    # the first line that contains key; the integer right after it
    for l in s.split('\n'):
        j = l.find(key)
        if j >= 0:
            m = re.match(r'\s*(\d+)', l[j + len(key):])
            if m: return int(m.group(1))
    return None
label = {}   # the text's label of each run
for l in block:
    for m in re.finditer(r'([a-z0-9]+(?:-[a-z]+)?(?:-\d+)?) \(v(\d)\)', l):
        label[m.group(1)] = int(m.group(2))
print('runs labelled in the text:', len(label))
fam = {}; ver = {}; ysum = 0; notended = []; rows = []
for fn in outs:
    s = open(os.path.join(U, fn)).read(); name = fn[:-4]
    if name == 'recount': continue
    if 'no assertion failed' not in s: notended.append(fn)
    if name.startswith('o15'):
        o15 = (fn, first_int(s, 'multisets: '), first_int(s, 'with a bad signing: ')); continue
    mode = s.split('\n')[0].split()[1]
    nm = first_int(s, '  multisets: '); nn = first_int(s, "multisets with N' not empty: ") or 0
    n2 = first_int(s, 'S3II: signings with at least two minimal divisors: ') or 0
    mx = first_int(s, 'the largest |Exc|: ') or 0; mm = first_int(s, 'largest number of minimal divisors of a signing: ') or 0
    y = (first_int(s, '(Y): pairs of divisors tested: ') or 0) + (first_int(s, '(Y2): pairs of divisors tested: ') or 0); ysum += y
    rows.append((name, mode, nm, nn, n2, mx, mm, y))
    f = fam.setdefault(mode, [[], 0, 0, 0, 0, 0]); f[0].append(name); f[1] += nm; f[2] += nn; f[3] += n2; f[4] = max(f[4], mx); f[5] = max(f[5], mm)
    if name not in label: print('NOT LABELLED IN THE TEXT:', name); continue
    v = ver.setdefault(label[name], [0, 0, 0, 0]); v[0] += 1; v[1] += nm; v[2] += nn; v[3] += n2
mine = ['o15 (Fact O15, fifteen elements; %s): multisets %d; with a bad signing %d' % o15]
for mode in sorted(fam):
    f = fam[mode]
    mine.append("%s: %s: multisets %d; with N' not empty %d; signings with at least two minimal divisors %d; largest |Exc| %d; largest number of minimal divisors %d" % (
        mode, ', '.join('%s (v%d)' % (r, label.get(r, 0)) for r in f[0]), f[1], f[2], f[3], f[4], f[5]))
for v in sorted(ver): mine.append("version %d, all its runs: %d runs; multisets %d; with N' not empty %d; signings with at least two minimal divisors %d" % (v, *ver[v]))
mine.append('(Y), (Y2): pairs of divisors tested, all runs (a pair is counted for every multiset): %d' % ysum)
errs = [f for f in os.listdir(U) if f.endswith('.err') and os.path.getsize(os.path.join(U, f)) > 0]
mine.append('every run ended with "no assertion failed": %s; error files that are not empty: %s' % ('yes' if not notended else 'NO ' + str(notended), ', '.join(errs) if errs else 'none'))
nb = 0
for k, l in enumerate(mine):
    same = (k < len(block) and block[k] == l); nb += same
    if not same: print('DIFFERS line', k, '\n  text :', block[k] if k < len(block) else None, '\n  files:', l)
print('lines of the block compared character by character:', len(mine), 'equal:', nb, 'of the block\'s', len(block), 'lines')
# the kinds table and the Fact T'' line
kinds = {}; ex = {}; t2 = {}
for fn in outs:
    s = open(os.path.join(U, fn)).read()
    for l in s.split('\n'):
        m = re.match(r"^    (\(\(.*\), \d+\)): (\d+)   e\.g\. on Z_(\d+), minimal divisors (\[[^\]]*\])", l)
        if m:
            kinds[m.group(1)] = kinds.get(m.group(1), 0) + int(m.group(2)); ex.setdefault(m.group(1), set()).add((fn, m.group(3), m.group(4)))
        m = re.search(r"Fact T'': largest number of signings bad at 5\^i e'' and not at 5\^i, under (\([^)]*\)): (\d+)", l)
        if m: t2.setdefault(m.group(1), []).append((int(m.group(2)), fn))
print('kinds, from the files:')
rest = block[len(mine):]
for k in sorted(kinds):
    tl = [l for l in rest if l.strip().startswith(k + ':')]
    m = re.match(r'\s*(\(\(.*\), \d+\)): (\d+); on Z_(\d+), minimal divisors (\[[^\]]*\]) \((\S+)\)', tl[0]) if tl else None
    ok = bool(m) and int(m.group(2)) == kinds[k] and (m.group(5), m.group(3), m.group(4)) in ex[k]
    print('  ', k, kinds[k], 'text line:', tl[0].strip() if tl else None, '| number equal and example in the named file:', ok)
print('kind lines in the text:', sum(1 for l in rest if l.startswith('  (((')), 'kinds in the files:', len(kinds))
for k in sorted(t2): print("Fact T'' under", k, ': largest', max(t2[k]), '; files with the key:', len(t2[k]), '; files with a value > 0:', sorted(f for v, f in t2[k] if v > 0))
print('the text line:', rest[-1])
print('largest |Exc| over all runs:', max(r[5] for r in rows), 'in', [r[0] for r in rows if r[5] == max(q[5] for q in rows)], '; largest number of minimal divisors over all runs:', max(r[6] for r in rows))
print('sum of the four version rows (multisets):', sum(v[1] for v in ver.values()), ' sum over the families:', sum(f[1] for f in fam.values()), ' runs:', sum(v[0] for v in ver.values()), len(rows))
for r in rows: print('   ', r)
