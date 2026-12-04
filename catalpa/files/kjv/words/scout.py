# Scouting for the study of rendering choices: WHOLE-BOOK TOTALS ONLY (nothing by book or by company is printed for any English Bible).
# For each Hebrew unit (a lemma with a coarse class) in 60 verses or more, the English words of the 1769 King James text that go with it, and the first pair of them that are alternatives.
# usage: python3 -I scout.py > scout.out
import sys, os, collections, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common
H, FORM = common.hebrew(); K = common.english('kjv1769'); V = [k for k in H if k in K]; N = len(V)
print(f'verses with Hebrew and King James words: {N}')
wc = collections.Counter(); uv = collections.defaultdict(list)
for k in V:
    wc.update(K[k])
    for u in set(H[k]): uv[u].append(k)
SEEN = {'and', 'unto', 'to', 'which', 'that', 'upon', 'on', 'into', 'but', 'saith', 'said', 'also', 'so', 'then', 'now', 'therefor', 'wherefor', 'becaus', 'for'}
def kin(x, y):          # two forms of one English word: one begins with the other, or they share all but the last two letters of the shorter
    a, b = sorted((x, y), key=len); return b.startswith(a) or (len(a) >= 4 and b.startswith(a[:-2]) and len(b) - len(a) <= 3) or (len(a) >= 3 and b.startswith(a[:-1]) and len(b) - len(a) <= 2)
marks = []; nunits = 0
for u, vs in uv.items():
    n = len(vs)
    if n < 60: continue
    nunits += 1; inc = collections.Counter()
    for k in vs: inc.update(K[k])
    cand = sorted(((a, w) for w, a in inc.items() if a >= 20 and a / n >= 0.10 and a / n >= 5 * (wc[w] - a) / (N - n) and w not in SEEN), reverse=True)[:5]
    for (ax, x), (ay, y) in itertools.combinations(cand, 2):
        if kin(x, y): continue
        both = sum(1 for k in vs if x in K[k] and y in K[k])
        if both <= 0.25 * min(ax, ay): marks.append((n, u, x, ax, y, ay, both)); break
marks.sort(reverse=True)
print(f'units in 60 verses or more: {nunits}; with a pair of alternative renderings by the rule: {len(marks)}')
for n, u, x, ax, y, ay, both in marks: print(f'   {u:10s} {FORM.get(u, ""):>8s} in {n:5d} verses: {x} {ax} / {y} {ay} (both {both})')
