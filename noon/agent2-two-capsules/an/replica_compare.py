"""replica_compare.py MY-ANSWERS REPLICA-REPORT : the second program's thirty answers (the tables of its report) beside mine (looks/replica-questions.out):
how many of the greatest decelerations are the same at two places, the largest difference in g and in the height of the worst moment."""
import re, sys
mine = {}; q = None
for ln in open(sys.argv[1], encoding='utf-8'):
    m = re.match(r'Q([123])\s+([\d.]+)\s+([\d.]+) g at\s+([\d.]+) km', ln)
    if m: mine[(m.group(1), '%.4g' % float(m.group(2)))] = (m.group(3), float(m.group(4))); continue
    m = re.match(r'Q4 (i+)\s+([\d.]+) g at\s+([\d.]+) km', ln)
    if m: mine[('4', m.group(1))] = (m.group(2), float(m.group(3)))
theirs = {}; q = None
for ln in open(sys.argv[2], encoding='utf-8'):
    m = re.match(r'Question (\d)', ln)
    if m: q = m.group(1); continue
    if q is None: continue
    f = ln.split()
    try:
        if q == '1' and len(f) == 4: theirs[('1', '%.4g' % float(f[1]))] = (f[2], float(f[3]))
        elif q in '23' and len(f) >= 3 and re.fullmatch(r'[\d.]+', f[0]) and re.fullmatch(r'\d+\.\d\d', f[1]): theirs[(q, '%.4g' % float(f[0]))] = (f[1], float(f[2]))
        elif q == '4' and len(f) == 4 and set(f[0]) == {'i'}: theirs[('4', f[0])] = (f[2], float(f[3]))
    except ValueError: pass
# question 1's bodies are 10 to the k/5: the report prints four figures of each, my list three decimals; match by rank
def by_rank(d, q): return [d[k] for k in sorted((k for k in d if k[0] == q), key=lambda k: float(k[1]) if q != '4' else len(k[1]))]
n = same = 0; dg = dh = 0.0; worst = None
for q in '1234':
    a, b = by_rank(mine, q), by_rank(theirs, q); assert len(a) == len(b) == {'1': 18, '2': 5, '3': 4, '4': 3}[q], (q, len(a), len(b))
    for (g1, h1), (g2, h2) in zip(a, b):
        n += 1; same += g1 == g2; dg = max(dg, abs(float(g1) - float(g2)))
        if abs(h1 - h2) > dh: dh = abs(h1 - h2); worst = (q, g1, h1, h2)
    print('question %s: %d entries; mine and the second program\'s greatest decelerations: %s' % (q, len(a), '; '.join('%s/%s' % (x[0], y[0]) for x, y in zip(a, b))))
print('REPLICA COMPARE: %d entries; the greatest deceleration the same at two places in %d; largest difference %.2f g; the height of the worst moment differs by at most %.2f km (question %s, the entry of %s g: %.2f and %.2f km)' % ((n, same, dg, dh) + worst))
