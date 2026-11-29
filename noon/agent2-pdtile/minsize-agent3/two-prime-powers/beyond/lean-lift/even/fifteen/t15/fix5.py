s = open('mkpart3.py').read()
a = "the bounds for II and III of Lemma S separately (only the total of each row); "
assert s.count(a) == 1
s = s.replace(a, "in these runs the bounds for II and III of Lemma S separately (only the total of each row; the three columns were set against their numbers in a run of their own, below); ")
a = "P('**Fourteen elements, Lemma C14 directly**"
assert s.count(a) == 1
add = r'''rr = load('run-rows-52.out')
P('**Lemma S, the three columns separately** (`test15rows.py`, output `run-rows-52.out`; multisets of the families `other`, `tree` and `h7` with a 3-split other than (13,1,1): %s; "N" = bad at some e prime to 3, "II" = bad at some 3^(j_0)·e, "III" = bad at some 3^j·e with j > j_0, e prime to 3; asserted: each of the three at most its column, Bad = N ∪ II ∪ III, and a signing bad at 3^j·e with 0 < j < j_0 is bad at e). Multisets: %d; failures: %d. Largest numbers met, with the column of Lemma S in brackets:' % (', '.join('%s %d' % kv for kv in sorted(rr['by_family'].items())), rr['multisets'], rr['failures'])); P()
P('| 3-split | multisets | largest \\|N\\| met (allowed) | largest \\|II\\| met (allowed) | largest \\|III\\| met (allowed) |'); P('|---|---|---|---|---|')
for k, e in sorted(rr['rows'].items(), key=lambda kv: -(kv[1][2] + kv[1][3])):
    assert e[1] <= e[4] and e[2] <= e[5] and e[3] <= e[6]
    P('| %s | %d | %d (%d) | %d (%d) | %d (%d) |' % (k, e[0], e[1], e[4], e[2], e[5], e[3], e[6]))
P()
'''
s = s.replace(a, add + a)
open('mkpart3.py', 'w').write(s)
c = open('part-c.md').read()
def rep(old, new):
    global c
    assert c.count(old) == 1, old[:40]
    c = c.replace(old, new)
rep("Tested only as totals per row (part 3), and the rows are far from what was met.", "Tested as totals per row in the main runs and column by column in one run of its own (part 3); several rows are far from what was met, some are within a few signings of it ((7,7,1), (12,2,1), (9,5,1), (11,3,1)).")
rep("(4) II and III of Lemma S were not tested separately. (5)", "(4) II and III of Lemma S were tested separately in one run only (part 3). (5)")
rep("`test15sq.py` (the run on moduli with 121 or 169, through the same `analyse15`),", "`test15sq.py` (the run on moduli with 121 or 169, through the same `analyse15`), `test15rows.py` with `run-rows-52.out` (the three columns of Lemma S),")
rep("`fix3.py`, `fix4.py` (changes to `mkpart3.py` and to the pieces of this text),", "`fix3.py`, `fix4.py`, `fix5.py` (changes to `mkpart3.py` and to the pieces of this text),")
open('part-c.md', 'w').write(c)
print('ok')
