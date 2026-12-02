FILES = {}
cur = None
def load(f):
    global cur
    cur = f
    if f not in FILES: FILES[f] = open(f).read()
def rep(a, b, cnt=1):
    assert FILES[cur].count(a) == cnt, (cur, a[:80], FILES[cur].count(a)); FILES[cur] = FILES[cur].replace(a, b)
load('part1.md')
rep("(12, 12, 8, 8 are attained: part 3.) For every other structure with (α) and (β), so: N′(B) = (Pure_i(B) \\ F_0(B)) ∪ A(B).", "(12, 12, 8, 8 are attained: part 3.) So for every other structure with (α) and (β): N′(B) = (Pure_i(B) \\ F_0(B)) ∪ A(B).")
load('part2.md')
rep("(For the powers of 7 this is the number 2 for seven elements in N24's list \"𝒟 = the powers of 7\".)", "(R14a's (D7) states this; for the powers of 7 it is also the number 2 for seven elements in N24's list \"𝒟 = the powers of 7\".)")
rep("Level i has a class of one element: Statement 1 (b). In both structures", "Level i has a class of one element, so by Statement 1 (b) no signing is bad at a divisor in which the exponent of 5 is above i. In both structures")
rep("the 2056 signings of A(B) have sums ±14, ±22: |N′(B)| = p + 2056 (counts: part 3). Now let S be", "the 2056 signings of A(B) have sums ±14, ±22: |N′(B)| = p + 2056 (counts: part 3 (2) and (3)). Now let S be")
for f, t in FILES.items(): open(f, 'w').write(t)
print('text edits 19 made in %d files' % len(FILES))
