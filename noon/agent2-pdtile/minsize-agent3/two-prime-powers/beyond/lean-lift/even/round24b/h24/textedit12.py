FILES = {}
cur = None
def load(f):
    global cur
    cur = f
    if f not in FILES: FILES[f] = open(f).read()
def rep(a, b, cnt=1):
    assert FILES[cur].count(a) == cnt, (cur, a[:80], FILES[cur].count(a)); FILES[cur] = FILES[cur].replace(a, b)
load('part1.md')
rep("(12, 12, 8, 8 are attained: part 3.)", "(12, 12, 8, 8 are attained: part 3.) For every other structure with (α) and (β), so: N′(B) = (Pure_i(B) \\ F_0(B)) ∪ A(B).")
for f, t in FILES.items(): open(f, 'w').write(t)
print('text edits 12 made in %d files' % len(FILES))
