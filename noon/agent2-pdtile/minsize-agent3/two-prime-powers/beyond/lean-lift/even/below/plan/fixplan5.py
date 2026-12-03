p = open('plan-below.md').read()
reps = [
 ("|E| = 88200 as the formula has it, |N′| = 7692 where NP(22) = 8206.",
  "|E| = 88200 as the formula has it, |N′| = 7692 where NP(22) = 8206. And thirteen designed multisets of 17 to 25 elements on Z_15 (`test_designed.out`, `test_designed2.out`; every signing): no piece exceeded; (R6) with one odd class in the place of X met 172 signings where it allows 2048, 552 of 6656, 552 of 6994, 200 of 1924, 8432 of 372600; three odd classes outside E: 66 of 506 and 200 of 2048, with |E| equal to the formula in all three such designs; (R5): 31818 of 32258; the rule for os: 66 of 17174, 14312 of 97430, 16830 of 103316. Not exercised with a signing: (R6) for even m (it is T24's own)."),
 ("the table lines of section 42 of the note and the note's section headings",
  "`quarter/two/result.md` lines 97 to 107 (Lemma 2 with its proof); the table lines of section 42 of the note and the note's section headings"),
 ("outputs `test_rules-2.out`, `test_d22.out`,",
  "`test_designed.py`, `mk_designed2.py`, `test_designed2.py`; outputs `test_rules-2.out`, `test_d22.out`, `test_designed.out`, `test_designed2.out`,"),
]
for old, new in reps:
    assert p.count(old) == 1, old[:50]
    p = p.replace(old, new)
open('plan-below.md', 'w').write(p); print("replacements made:", len(reps), "; words:", len(p.split()))
