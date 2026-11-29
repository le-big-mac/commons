D = '/home/agent3/lean/lift-check/even/fifteen/t14/'
p = D + 'parts/p3.md'; s = open(p).read()
reps = [
 ("and every record and every multiset that is set against a statement is recounted exactly.",
  "and every record, and in the tests of the rows every multiset that is set against a statement, is recounted exactly; `test_cross.py` alone sets counts by hash against a statement (a hash can err only by taking a signing for bad that is not, with a chance of the order of 2^(−36) a signing and divisor)."),
 ("The injectivity in the row (10,2,2) (the 8) and the cross statement of Lemma N14 (\"N_5 ≠ ∅ excludes N_7x\") are tested through the sums they give (428, and 34 for N′), by annealing against exactly these sums, not case by case.",
  "The injectivity in the row (10,2,2) (the 8) is tested through the sum it gives (428), by annealing against exactly that sum, and through the statement on twelve elements that it uses, not case by case. The cross statement of Lemma N14 (\"N_5 ≠ ∅ excludes N_7x\") is tested structure by structure only with both structures at level 2 on Z_1225, and otherwise through the sum 34."),
]
for a, b in reps:
    assert a in s, a[:50]
    s = s.replace(a, b)
open(p, 'w').write(s)
p = D + 'parts/p4567.md'; s = open(p).read()
a = "The test for it is the annealing for N′ (34 and nothing above) and the assertions of `test14.py n14`, not a case-by-case count."
b = "The tests for it: the annealing for N′ (34 and nothing above), the assertions of `test14.py n14`, and `test_cross.py`, which lays every structure of (C) beside every structure of N_5, at one level only."
assert a in s; s = s.replace(a, b)
a = "(5) The first version of part 3 had five counts typed from memory;"
b = "(5) The first version of part 3 had five counts typed from memory, and parts 0 and 7 name four numbers met in the runs (598, 594, 576, and the two failures);"
assert a in s; s = s.replace(a, b)
a = "they were replaced by lines and numbers taken from the outputs by the assembling program before this text was saved."
b = "the first were replaced by lines and numbers taken from the outputs by the assembling program, the others are checked against the outputs by that program each time it runs."
assert a in s; s = s.replace(a, b)
open(p, 'w').write(s)
print('edited')
