# Referee: totals of the runs, read from the outputs (no number typed)
import ast, re, glob, os
runs = ['pairs-named.out', 'climb-kfirst.out', 'climb-cfirst.out', 'climb-equal.out', 'climb-equal822.out', 'pairs-random5.out',
        'climb-k442.out', 'climb-k433.out', 'climb-k73.out', 'climb-k82.out', 'climb-k55.out']
tot = {}
pairs = 0
for f in runs:
    txt = open(f).read()
    m = re.search(r'pairs whose STEPS were asserted, by case: (\{.*\})', txt)
    d = ast.literal_eval(m.group(1))
    n = d.get('i', 0) + d.get('ii', 0)
    pairs += n
    for k, v in d.items():
        tot[k] = tot.get(k, 0) + v
    big = max(int(x) for x in re.findall(r'the largest count: (\d+) pairs', txt))
    print(f"{f}: {n} pairs; by case {d}; the largest count {big}; 'no assertion failed' printed: {'no assertion failed' in txt}; error file empty: {os.path.getsize(f[:-4] + '.err') == 0}")
print("together:", pairs, "pairs; by case:", tot)
cl = {}
for f in ['m12-run3.out', 'm12-run4.out']:
    txt = open(f).read()
    print(f, re.search(r'(\d+) classes of twelve', txt).group(1), "classes; 'no assertion failed' printed:", 'no assertion failed' in txt, "; error file empty:", os.path.getsize(f[:-4] + '.err') == 0)
    for m in re.finditer(r'^   \(([\d, ]+)\): (\d+) classes; Lemma M12 \(b\): (\d+); the largest \|Z_>=\| met: (-?\d+)', txt, re.M):
        s = m.group(1)
        c = cl.setdefault(s, [0, int(m.group(3)), -1])
        c[0] += int(m.group(2)); c[2] = max(c[2], int(m.group(4)))
print("classes of twelve by 3-split (number of classes in the two runs, the lemma's number, the largest |Z_>=| met):")
print("   " + "; ".join(f"({s}): {v[0]}, {v[1]}, {v[2]}" for s, v in cl.items()))
print("   together", sum(v[0] for v in cl.values()))
for f in sorted(glob.glob('*.err')):
    if os.path.getsize(f):
        print("NOT EMPTY:", f)
print("error files looked at:", len(glob.glob('*.err')))
