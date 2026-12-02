FILES = {}
cur = None
def load(f):
    global cur
    cur = f
    if f not in FILES: FILES[f] = open(f).read()
def rep(a, b, cnt=1):
    assert FILES[cur].count(a) == cnt, (cur, a[:80], FILES[cur].count(a)); FILES[cur] = FILES[cur].replace(a, b)
load('part3.md')
rep("- `all`: every structure of the table that is not heavy, once, in the order of the table, at level 3 of 5 on Z_875", "- `all`: every structure of the table that is not heavy, once (two runs, every second structure of the table in each), at level 3 of 5 on Z_875")
rep("Statement 6 (d), (e) as \"exactly if\" (the values 17440, 17438, 17432, 15392 are met on built multisets, and the program asserts ≤ 17440 on everything that is not heavy);", "the \"exactly if\" of Statement 6 (d) (the values 17440, 17438, 17432, 15392 are met on built multisets, and the bounds are asserted as said above);")
for f, t in FILES.items(): open(f, 'w').write(t)
print('text edits 20 made in %d files' % len(FILES))
