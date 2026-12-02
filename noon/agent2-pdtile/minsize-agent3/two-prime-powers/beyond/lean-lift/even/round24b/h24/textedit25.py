FILES = {}
cur = None
def load(f):
    global cur
    cur = f
    if f not in FILES: FILES[f] = open(f).read()
def rep(a, b, cnt=1):
    assert FILES[cur].count(a) == cnt, (cur, a[:80], FILES[cur].count(a)); FILES[cur] = FILES[cur].replace(a, b)
load('part1.md')
rep("**Statement 4b (Lemma C5: the two structures of five groups with 2016 pure signings).**", "**Statement 4b (Lemma C5: the two structures of five groups with 2016 pure signings; in (c) the method of R14a's Lemma V and R18a's Lemma V20, used at a level below i: part 5).**")
rep("**Statement 4 (Lemma V: two even full groups; U20's (E3) with two groups).**", "**Statement 4 (Lemma V: two even full groups; U20's (E3) with two groups; the letter V is this text's, for the case of its table, and is not R14a's Lemma V).**")
for f, t in FILES.items(): open(f, 'w').write(t)
print('text edits 25 made in %d files' % len(FILES))
