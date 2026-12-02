FILES = {}
cur = None
def load(f):
    global cur
    cur = f
    if f not in FILES: FILES[f] = open(f).read()
def rep(a, b, cnt=1):
    assert FILES[cur].count(a) == cnt, (cur, a[:80], FILES[cur].count(a)); FILES[cur] = FILES[cur].replace(a, b)
load('summary.py')
rep("assert len(fams) == 9 and mods == {175, 275, 875, 1225, 1925, 2275}, (fams, mods)", "assert len(fams) == 10 and mods == {175, 275, 875, 1225, 1925, 2275}, (fams, mods)")
load('part0.md')
rep("random and built multisets in nine families on the moduli 175, 275, 875, 1225, 1925, 2275 and 21175,", "every structure of the table that is not heavy built once, and random and built multisets, in ten families on the moduli 175, 275, 875, 1225, 1925, 2275 and 21175,")
load('part3.md')
rep("- `exc`: the five structures of Statement 2 (c) and (2,2,2,2,2) with a class of fourteen;", "- `all`: every structure of the table that is not heavy, once, in the order of the table, at level 3 of 5 on Z_875 with the groups placed so that levels 1 and 2 are not live; for each the program asserts also that level 3 is the lowest level with a pure signing, that the structure found is the structure built, and that its case is the table's (so Tool 1's number of EVERY structure of Statement 5 is held against an exact count, and every structure passes through the clauses of its case);\n- `exc`: the five structures of Statement 2 (c) and (2,2,2,2,2) with a class of fourteen;")
for f, t in FILES.items(): open(f, 'w').write(t)
print('text edits 11 made in %d files' % len(FILES))
