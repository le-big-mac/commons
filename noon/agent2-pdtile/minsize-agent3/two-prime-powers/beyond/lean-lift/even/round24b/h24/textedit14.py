FILES = {}
cur = None
def load(f):
    global cur
    cur = f
    if f not in FILES: FILES[f] = open(f).read()
def rep(a, b, cnt=1):
    assert FILES[cur].count(a) == cnt, (cur, a[:80], FILES[cur].count(a)); FILES[cur] = FILES[cur].replace(a, b)
load('part1.md')
rep("(If 5 has no live level: N′(B) = A(B), at most 2056: N24's Lemma N24 (e), not mine.)\n",
    """(If 5 has no live level: N′(B) = A(B), at most 2056: N24's Lemma N24 (e), not mine.)

The cases of (a) and (b) in one table (B not heavy; i the lowest level of 5 with a pure signing; every number is asserted in `tabh24.py`):

| case | level i | N′(B) lies in | by | \\|N′(B)\\| at most |
|---|---|---|---|---|
| (a) | no pure signing at any level | N_7 ∪ N_11 ∪ N_13 ∪ N_17 ∪ N_19 | N24's Lemma C24 | 14572 |
| E24 | one full group, 2, 4 or 6 others | Pure_i ∪ A ∪ T⁺ ∪ T″ | N24's Lemma E24 | **17440**; 16456 outside ((6,4,4,4,4); 2) |
| E⁺ | one full group, at least 8 others | Pure_i ∪ A ∪ T⁺ ∪ T″ | Statement 3 | 11016 |
| O24 | (15,1^4)+(1^5) | Pure_i ∪ A ∪ M | N24's Lemma O24 | 14942 |
| M | two or more full groups, a class of one element, at most four groups | Pure_i ∪ A ∪ T″ | Statement 2 | 12364 |
| V | two even full groups | Pure_i ∪ A | Statement 4 | 3688 |
| C5 | the two structures of five groups with 2016 pure signings | Pure_i ∪ A ∪ X_j | Statement 4b | 5274 |
| C | two or more full groups, a class of one element, at least five groups, not C5 | Pure_i ∪ N_7 ∪ N_11 ∪ N_13 ∪ N_17 ∪ N_19 | N24's Lemma C24 | 16252 (crude) |
""")
for f, t in FILES.items(): open(f, 'w').write(t)
print('text edits 14 made in %d files' % len(FILES))
