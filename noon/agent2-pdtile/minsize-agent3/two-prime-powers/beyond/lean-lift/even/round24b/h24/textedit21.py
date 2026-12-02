FILES = {}
cur = None
def load(f):
    global cur
    cur = f
    if f not in FILES: FILES[f] = open(f).read()
def rep(a, b, cnt=1):
    assert FILES[cur].count(a) == cnt, (cur, a[:80], FILES[cur].count(a)); FILES[cur] = FILES[cur].replace(a, b)
load('part0.md')
rep("*Given:* Q3's (F1), (F2), Lemma G; T18's Fact E; T20's Fact E14; (8.2) to (8.8) and |N′| ≤ 2, 8, 34 for ten, twelve, fourteen elements;", "*Given:* Q3's (F1), (F2), (F3), Lemma G; T18's Fact E; T20's Fact E14; (8.2) to (8.8) and |N′| ≤ 2, 8, 34 for ten, twelve, fourteen elements; |N| ≤ 1202 for fifteen elements (T15's Proposition B′, in Statement 4b);")
load('part4.md')
rep("Of its referees' reports I read the lines that name 17440 or 24868 (a search by those two numbers), no more.", "Of its referees' reports I read the lines that name 17440 or 24868 (a search by those two numbers) and the lines that the searches by words of part 5 found, no more.")
for f, t in FILES.items(): open(f, 'w').write(t)
print('text edits 21 made in %d files' % len(FILES))
