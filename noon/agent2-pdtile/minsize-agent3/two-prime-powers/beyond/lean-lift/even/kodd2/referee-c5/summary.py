# Totals over the finished runs, read from their outputs (the shallower runs exh15.out, exh21.out are contained in
# exh15_9.out, exh21_7.out and are not added).
import re, sys
runs = ['exh3', 'exh15_9', 'exh21_7', 'exh33_6', 'exh105_4', 'sub15', 'sub21', 'rand105', 'rand165', 'rand195', 'rand1155', 'rand39',
        'exh5', 'exh7', 'exh35', 'exh55', 'exh385']
tot = {}
grand = 0
fails = 0
pairs = 0
posnew = 0
pos = {}
eqc = {}
for r in runs:
    try:
        txt = open(r + '.out').read()
    except FileNotFoundError:
        print(r, 'MISSING'); continue
    m = re.search(r'^=== (.*?): L=(\d+); decorations (\d+); sizes (\d+)\.\.(\d+); FAILURES (\d+)', txt, re.M)
    if not m:
        print(r, 'NO REPORT LINE'); continue
    n = int(m.group(3)); grand += n; fails += int(m.group(6))
    shapes = {}
    for line in re.findall(r'^    kind .*$', txt, re.M):
        body = line.split(':', 1)[1].split('[')[0]
        for part in body.split(','):
            part = part.strip()
            name, cnt = part.rsplit(' ', 1)
            shapes[name] = shapes.get(name, 0) + int(cnt)
            tot[name] = tot.get(name, 0) + int(cnt)
    assert sum(shapes.values()) == n, (r, shapes, n)
    pm = re.search(r'pairs \(D, d>1\): (\d+); P\(new at d\) > 0 in (\d+); N_d > 0 by kind of d: (\{.*?\})', txt)
    pairs += int(pm.group(1)); posnew += int(pm.group(2))
    for k, v in eval(pm.group(3)).items():
        pos[k] = pos.get(k, 0) + v
    em = re.search(r"Lemma C's bound, by kind of d: (\{.*?\})", txt)
    for k, v in eval(em.group(1)).items():
        eqc[k] = eqc.get(k, 0) + v
    am = re.search(r'accounting with equality in (\d+) of (\d+); \(a\) with equality in (\d+)', txt)
    print(f"{r:9s} L={m.group(2):>4s} sizes {m.group(4)}..{m.group(5):>2s} decorations {n:>8d} failures {m.group(6)}  accounting strict in {int(am.group(2)) - int(am.group(1))}, (a) equal in {am.group(3)}  [{m.group(1)[:60]}]")
    print("          " + ", ".join(f"{k} {v}" for k, v in shapes.items()))
print("TOTAL decorations", grand, "failures", fails)
print("by shape:", ", ".join(f"{k} {v}" for k, v in tot.items()), " sum", sum(tot.values()))
print("pairs (D, d>1):", pairs, "; P(new at d) > 0 in", posnew)
print("N_d > 0 by kind of d:", pos)
print("P(new at d) = Lemma C's bound by kind of d:", eqc)
