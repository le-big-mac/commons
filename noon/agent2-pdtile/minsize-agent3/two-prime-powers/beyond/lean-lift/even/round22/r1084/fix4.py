"""R1084: one-off replacements in parts 5 and 7 (each Old must stand exactly once)."""
def rep(f, old, new):
    s = open(f).read(); assert s.count(old) == 1, (f, old[:60], s.count(old)); open(f, 'w').write(s.replace(old, new))
rep('part5.md', "- **The numbers 100800, 4532, 21024, 30816**", "- **The multiset with 832464:** its residues modulo 105 were found by the coordinator's search program (`twenty/annealpairs.py`, run by me on Z_105 with the first split held); the 3-tree under it is the one of Lemma A108's case (C3) (iii), and the lift is mine. The two built multisets on Z_15 with |S_Y| = 1680 and |S_X| = 1792 are mine.\n- **The numbers 100800, 4532, 21024, 30816**")
rep('part5.md', "the order of levels j_X < j_Y < j_6 and the multiset with 832316 (the planner's multiset with two levels exchanged).", "the order of levels j_X < j_Y < j_6 and the multiset with 832316 (the planner's multiset with two levels exchanged); the second counter `count2.py`.")
rep('part7.md', "- **The searches** (part 3) are short and on multisets of pairs; they bound nothing.", "- **The searches** (part 3) are short: at level 1 the coordinator's program on multisets of pairs with the first split held (the runs named in part 3), and the lifts of what it found; no search with single elements, none in another row. They bound nothing.")
print('parts 5 and 7 edited')
