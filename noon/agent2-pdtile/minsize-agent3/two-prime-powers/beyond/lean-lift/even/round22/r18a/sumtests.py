"""R18a: a summary of the test outputs of this folder, for part 3 of the text (reads the .out files; counts nothing itself).
For each family of runs: the number of runs and of multisets (the sums of the runs' own 'done N multisets' lines), whether
every run ended with its 'done' line and an empty .err file, and the largest values that the runs printed ('max' lines)."""
import glob, os, re


def read(pattern):
    files = sorted(glob.glob(pattern))
    tot = 0; ok = True; mx = {}; cnt = {}
    for f in files:
        txt = open(f).read()
        m = re.search(r'done (\d+) multisets', txt)
        if not m: ok = False
        else: tot += int(m.group(1))
        err = f[:-4] + '.err'
        if not os.path.exists(err) or os.path.getsize(err) > 0: ok = False
        if 'RECORD BEATEN' in txt: ok = False; print('   RECORD BEATEN in', f)
        if 'no assertion failed' not in txt: ok = False
        for ln in txt.splitlines():
            m = re.match(r'\s+max (.*) (-?\d+)$', ln)
            if m:
                k = m.group(1); v = int(m.group(2))
                if k.endswith("'n')") or k.endswith(": n") or "'n'," in k or 'L5 unions' in k:
                    cnt[k] = cnt.get(k, 0) + v
                else:
                    mx[k] = max(mx.get(k, -10 ** 9), v)
    return files, tot, ok, mx, cnt


def head(name, pattern, files, tot, ok):
    print('%s: %d runs (%s), %d multisets; every run complete, "no assertion failed", empty error file: %s' % (name, len(files), pattern, tot, ok))


# twenty-two elements
files, tot, ok, mx, cnt = read('fam[AB][12].out')
print('first four runs (the trade and 131498 under (6,4,4,4,4) asserted; twenty-two elements): %d runs, %d multisets, complete: %s' % (len(files), tot, all('done' in open(f).read() and os.path.getsize(f[:-4] + '.err') == 0 for f in files)))
tot22 = tot
files, tot, ok, mx, cnt = read('fam-*.out')
head('families of twenty-two elements, every clause (chk22.py)', 'fam-*.out', files, tot, ok)
tags = sorted({k.split("'")[1] for k in cnt if k.startswith("('") and k.endswith("'n')")})
for t in tags:
    g = lambda key: mx.get("('%s', '%s')" % (t, key))
    line = '   %-12s %5d multisets: largest out0 %s, |S| %s, X_W %s, |N\'(B)| %s' % (t, cnt["('%s', 'n')" % t], g('out0'), g('S'), g('XW'), g('Np'))
    if g('trade') is not None: line += ', trade %s' % g('trade')
    print(line)
zs = sorted((k, v) for k, v in mx.items() if k.startswith("('Z',"))
print('   largest |Exc(A)|, |Exc(A\')| over all these multisets: %d, %d' % (max(v for k, v in mx.items() if k.endswith("'ExcA')")), max(v for k, v in mx.items() if k.endswith("'ExcA2')"))))
print('   largest |Z(C)| by the 3-split of C: ' + '; '.join('%s: %d' % (k[6:-1], v) for k, v in zs))
print('twenty-two elements with first split (18,2,2), all runs: %d multisets' % (tot22 + tot))
# eighteen elements
files, tot, ok, mx, cnt = read('z18-*.out')
head('eighteen elements (Lemma Z18, Fact Z14, Lemma H22 (a), Lemma L5)', 'z18-*.out', files, tot, ok)
splits = sorted({k.split("), '")[0][1:] + ')' for k in mx if k.startswith('((')})
print('      largest |Z(C)| by 3-split, all multisets / those in the case alpha (classes (6,4,4,4) modulo 5): ' + '; '.join(
    '%s: %s / %s' % (sp, mx.get("(%s, 'any')" % sp, '-'), mx.get("(%s, 'alpha')" % sp, '-')) for sp in splits))
print('      multisets in the case alpha: %d; largest |Z(C_14)| (Fact Z14): %d' % (sum(v for k, v in cnt.items() if "'alpha'" in k), mx['Z14']))
print('      Lemma L5, unions U of two classes in the case alpha, by |U|: ' + '; '.join(
    '%d elements: %d unions, largest |N\'(U)| %d' % (r, cnt["('L5 unions', %d)" % r], mx['("L5 N\'(U) largest", %d)' % r]) for r in (4, 8, 10, 12, 14, 16) if "('L5 unions', %d)" % r in cnt))
# twenty elements
for name, pattern in (('twenty elements, random and aligned deals (Fact E20+, Lemmas U20, V20)', 'u20-[0-9]*.out'), ('twenty elements around the named multisets (elements replaced)', 'u20-p*.out')):
    files, tot, ok, mx, cnt = read(pattern)
    head(name, pattern, files, tot, ok)
    print('      largest |Exc(A)| %s, largest |N\'(A)| %s; with sizes (5,4,4,4,3): %s multisets, largest |N\'| %s; with sizes (6,4,4,3,3): %s, %s' % (
        mx.get('Exc'), mx.get('Np'), cnt.get("('n', (5, 4, 4, 4, 3))"), mx.get("('Np', (5, 4, 4, 4, 3))"), cnt.get("('n', (6, 4, 4, 3, 3))"), mx.get("('Np', (6, 4, 4, 3, 3))")))
    for f in files:
        for ln in open(f).read().splitlines():
            if ln.startswith('perturb'): print('      ' + ln.replace('perturb ', '').replace(' elements replaced: done', ' replaced:').replace(' of them with Exc not empty', ' with Exc not empty'))
# twenty-two elements, moduli prime to 3
files, tot, ok, mx, cnt = read('nh22-*.out')
head('twenty-two elements on moduli prime to 3 (Lemma NH)', 'nh22-*.out', files, tot, ok)
print('      heavy: %d multisets, largest |N\'| %d; not heavy: %d multisets, largest |N\'| %d, |N_5 - F_0| %d, |A| %d; not heavy with |N_5 - F_0| > 3600: %d' % (
    cnt["('heavy', 'n')"], mx["('heavy', 'Np')"], cnt["('not heavy', 'n')"], mx["('not heavy', 'Np')"], mx["('not heavy', 'N5')"], mx["('not heavy', 'A')"], cnt['not heavy, N5 > 3600: n']))
import re as _re
print('single counts:')
for f in ('rec22.out', 'float22-record.out', 'tab18.out', 'tool1.out'):       # named18.out, u20-named.out, v20named.out: see the files
    for ln in open(f).read().rstrip().splitlines():
        if ln.startswith('   max') or ln.startswith("{'j0'") or ln.startswith('ok ') or ln == 'no assertion failed' or ln.startswith('record on') or ln.startswith('total=219190'): continue
        if f == 'tool1.out' and (ln.startswith('  ') or ln.startswith('structures')): continue
        if f == 'tab18.out' and ln.startswith('Lemma Z18'): continue
        ln = _re.sub(r'\[(\d+, \d+, \d+), (?:\d+, ){6,}\d+\]', r'[\1, …]', ln)
        print('   %s: %s' % (f, ln))
