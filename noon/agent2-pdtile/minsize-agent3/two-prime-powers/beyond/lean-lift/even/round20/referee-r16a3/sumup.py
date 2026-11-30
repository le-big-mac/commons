# sumup.py -- adds up the family runs (fam-*.out): multisets by the structure of 5, the largest value of every key, failures
import ast, glob, re
from collections import Counter, defaultdict
tot = Counter(); mx = defaultdict(lambda: defaultdict(int)); fails = 0; runs = []; notes = Counter(); xw = defaultdict(int); allmx = defaultdict(int)
for f in sorted(glob.glob('fam-*.out')):
    for line in open(f):
        m = re.match(r'seed (\d+) mode (\w+): (\d+) multisets of the row, (\d+) seconds; FAILURES: (\d+)', line)
        if m:
            runs.append((f, int(m.group(3)), int(m.group(4)), int(m.group(5)))); fails += int(m.group(5))
        m = re.match(r'  structure of 5 (.*?): (\d+) multisets; largest values: (\{.*\})', line)
        if m:
            k = m.group(1); tot[k] += int(m.group(2))
            for q, v in ast.literal_eval(m.group(3)).items():
                if q == 'slack(i)': mx[k][q] = min(mx[k].get(q, 10 ** 9), v)
                else: mx[k][q] = max(mx[k][q], v)
        m = re.match(r'  notes: (\{.*\})', line)
        if m:
            for q, v in ast.literal_eval(m.group(1)).items():
                if 'largest' in q: notes[q] = max(notes[q], v)
                else: notes[q] += v
        m = re.match(r'  X_W by the 3-split of C \(largest met\): (\{.*\})', line)
        if m:
            for q, v in ast.literal_eval(m.group(1)).items(): xw[q] = max(xw[q], v)
print("runs (file, multisets, seconds, failures):", runs)
print("multisets in all:", sum(r[1] for r in runs), "; failures in all:", fails)
print("by the structure of 5:", dict(tot))
for k in tot:
    d = dict(mx[k])
    print("  %s: largest S %d, X_W %d, s_C %d, |S'(C)| %d, N' %d, Bad outside F_0 %d, 4 s_C + S %d, 4 s_C + S + N' %d, T and N' %d; least slack of (i) %d%s"
          % (k, d['S'], d['XW'], d['sC'], d['S1C'], d['NP'], d['BAD'], d['4sC+S'], d['4sC+S+NP'], d['TandNP'], d['slack(i)'],
             ("; S with C meeting all five: %d (each pair in a class), %d (a pair over two classes)" % (d.get('S when C meets all five, bound 64', 0), d.get('S when C meets all five, bound 68', 0))) if k == '(4, 4, 4, 4, 4)' else ''))
print("largest s_C of all:", max(mx[k]['sC'] for k in tot), "; largest |S'(C)|:", max(mx[k]['S1C'] for k in tot), "; largest X_W:", max(mx[k]['XW'] for k in tot))
print("notes added up (the 'largest' ones are maxima):", dict(notes))
print("X_W by the 3-split of C, largest met (three largest classes of sixteen and the rest):", sorted(((k, v) for k, v in xw.items() if v), key=lambda t: -t[1]))
