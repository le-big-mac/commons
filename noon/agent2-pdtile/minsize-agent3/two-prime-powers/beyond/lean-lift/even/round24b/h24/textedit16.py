FILES = {}
cur = None
def load(f):
    global cur
    cur = f
    if f not in FILES: FILES[f] = open(f).read()
def rep(a, b, cnt=1):
    assert FILES[cur].count(a) == cnt, (cur, a[:80], FILES[cur].count(a)); FILES[cur] = FILES[cur].replace(a, b)
load('summary.py')
rep("print('Case E24, the structures with the largest bounds, from the runs of the family `top` (bound of N24\\'s Lemma E24; the largest |N′| met):')\nprint()\nfor k in sorted(met, key=lambda k: (k[2], -k[1])):\n    print('- `%s`: %s: bound %d, met %d%s' % (k[2], k[0], k[1], met[k], ' (the bound is met)' if met[k] == k[1] else ''))\n",
    "print('Case E24, the structures with the largest bounds in the run of the family `top` on Z_1925, where the modulus has 7 and 11 (bound of N24\\'s Lemma E24; the largest |N′| met): ' + '; '.join('%s: bound %d, met %d%s' % (k[0].replace(' ; classes outside (2) in 1 group', ' with a class of two outside'), k[1], met[k], ' (the bound is met)' if met[k] == k[1] else '') for k in sorted([k for k in met if 'top-1925' in k[2]], key=lambda k: -k[1])[:6]) + '.')\n")
for f, t in FILES.items(): open(f, 'w').write(t)
print('text edits 16 made in %d files' % len(FILES))
