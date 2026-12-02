FILES = {}
cur = None
def load(f):
    global cur
    cur = f
    if f not in FILES: FILES[f] = open(f).read()
def rep(a, b, cnt=1):
    assert FILES[cur].count(a) == cnt, (cur, a[:80], FILES[cur].count(a)); FILES[cur] = FILES[cur].replace(a, b)
load('part5.md')
rep("(U20's Statement 10 (vi) has the like, 4, for (13,1^4)+(1^5) at twenty-two).", "(U20's Statement 10 (vi) has the like, 4, for (13,1^4)+(1^5) at twenty-two; the pattern itself, fourteen equal signs on a large class together with a least class, by Fact E14, is older: T20 has it for its heavy list (12,2,2,2,2), N24 in Lemma E24 (d)).")
for f, t in FILES.items(): open(f, 'w').write(t)
print('text edits 24 made in %d files' % len(FILES))
