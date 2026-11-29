"""mkpart3.py: the kinds 'y', 'z' and one sentence on when they were added; part 6 item 2 and the list of files"""
m = open('mkpart3.py').read()
old = "'ex15s': 'ALL multisets on Z_15"
assert old in m
m = m.replace(old, "'y': 'the kind y alone: 3-split (8,2,2), both ten-element multisets C_8 ∪ P and C_8 ∪ P′ laid so that they carry the third kind of N′ of N1\\'s Lemma N ((4,1^6) at 7 with (6,1,1,1,1) at 5), about 3 in 10 with one residue redrawn', "
              "'z': 'the kind z alone: the same with the second kind of N′ (two full groups (1,1,1,1,1) of 5), about 3 in 10 with one residue redrawn', " + old)
old = "    elif 'multisets by split' in head:"
assert old in m
m = m.replace(old, "    elif kind in ('y', 'z'): ms = '; moduli ' + head.split('moduli ')[-1]\n" + old)
old = "out.append('By 3-split, over these runs (signings of 4096):\\n')"
assert old in m
m = m.replace(old, "out.append('The kinds y and z were added after the runs `twelve-fam-11.out` and `twelve-fam-31.out` (in those, the two extra signings of the row (8,2,2) come from the kind of the multiset on Z_45, where C_8 ∪ P is (2,2,2,2,2) at 5: the first kind of N′ of N1\\'s Lemma N). `twelve-fam-41.out` contains the kind y; `twelve-y-44.out` and `twelve-z-45.out` are the kinds y and z alone (z is never drawn by the family itself).\\n')\n" + old)
open('mkpart3.py', 'w').write(m)
p = open('part4567.md').read()
old = 'four signings in N′ the row would read 156 or more. I did not recount N′ for ten elements.'
assert old in p
p = p.replace(old, 'four signings in N′ the row would read 156 or more. I did not recount N′ for ten elements; what is tested is the\n   consequence (at most 2 further signings of II in every multiset of split (8,2,2) of part 3; each of the three kinds\n   of N′ of N1\'s Lemma N was built on purpose for the two ten-element multisets).')
open('part4567.md', 'w').write(p)
a = open('assemble.py').read()
a = a.replace("`t12ex15.py`, `t14ex.py`", "`t12ex15.py`, `t12y.py`, `t14ex.py`").replace("`addb.py`, `edit15.py`", "`addb.py`, `addy.py`, `addz.py`, `edit15.py`, `fix8.py`, `fix9.py`").replace("the three trial outputs `trial-*.out` (25 seconds each; one of them with the wrong assertion named in part 7)", "the trial outputs `trial-*.out` (three of 25 seconds, one of them with the wrong assertion named in part 7, and one of 15 seconds for the kind y)")
a = a.replace("a family built for Lemma N12 and the row (8,2,2), all multisets containing 0 on Z_9", "a family built for Lemma N12 and the row (8,2,2) with two more built kinds for that row, all multisets containing 0 on Z_9")
open('assemble.py', 'w').write(a); print('ok')
