FILES = {}
cur = None
def load(f):
    global cur
    cur = f
    if f not in FILES: FILES[f] = open(f).read()
def rep(a, b, cnt=1):
    assert FILES[cur].count(a) == cnt, (cur, a[:80], FILES[cur].count(a)); FILES[cur] = FILES[cur].replace(a, b)
load('part3.md')
rep("computed again from the formulas of N24's Lemma E24 (c), (d);", "computed again from the formulas of N24's Lemma E24 (c), (d), and that the fourteen rule-E lines which N24's own output `tab24.out` prints agree with them number for number (p, t, t″ and the sum);")
rep("in case C: 1680, 1600, and at least five groups;", "in case C: 1680 and its five structures, 1600, and at least five groups;")
rep("and |N′(B)| > 16252 only with that or (6,6,4,4,2) or (8,4,4,4,2) and one class of two outside;", "and |N′(B)| > 16252 only with that or (6,6,4,4,2) or (8,4,4,4,2) and one class of two outside; on a modulus prime to 11 at most 17432 and prime to 7 at most 15392 (Statement 6 (e): asserted for each multiset in the two runs of `all`, which were made last, and by `summary.py` on the largest value of every run);")
load('part4.md')
rep("(22 structures, 17440, 16456, …: they agree with `tab24.out`)", "(22 structures, 17440, 16456, …: `tabh24.py` reads `tab24.out` and asserts that its fourteen printed rule-E lines agree)")
for f, t in FILES.items(): open(f, 'w').write(t)
print('text edits 18 made in %d files' % len(FILES))
