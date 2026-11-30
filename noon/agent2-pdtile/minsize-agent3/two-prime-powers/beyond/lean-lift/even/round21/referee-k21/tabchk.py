# Assertions on the referee's table (tab.py) against the numbers of Lemma Z21 as K21 states them, and the number of
# placements counted as K21's zq21.py counts them (every structure without a U-piece of one element, every way to put
# each of S_3, S_5, S_7 into a piece (by its index) or into none, with room).
import itertools
import tab

TEXT_TOP = {11: [994, 944, 930, 924, 816, 774, 760, 756, 700, 684], 13: [272, 258, 252, 228, 210, 200, 180, 162, 152, 144],
            17: [20, 18, 12, 8, 2, 0], 19: [6, 4, 0]}
TEXT_PLACEMENTS = {11: 1966, 13: 588, 17: 36, 19: 7}
TEXT_STRUCT = {11: (481, 181), 13: (185, 75), 17: (20, 10), 19: (5, 3)}
for q in (11, 13, 17, 19):
    st = tab.structures(q)
    no1 = [s for s in st if 1 not in s[2]]
    assert (len(st), len(no1)) == TEXT_STRUCT[q], (q, len(st), len(no1))
    n = 0
    for (k, T, U) in no1:
        pieces = list(T) + list(U)
        for pl in itertools.product([None] + list(range(len(pieces))), repeat=3):
            if all(sum(tab.SIZE[p] for p, i in zip((3, 5, 7), pl) if i == j) <= size for j, size in enumerate(pieces)):
                n += 1
    rows = tab.table(q)
    vals = sorted({r[0] for r in rows}, reverse=True)
    assert vals[:len(TEXT_TOP[q])] == TEXT_TOP[q], (q, vals[:12])
    top = [r for r in rows if r[0] == vals[0]]
    second = [r for r in rows if r[0] == vals[1]]
    print(f"q = {q}: structures {len(st)}, without a U-piece of one element {len(no1)}: as in the text (ASSERTED); "
          f"placements counted with the pieces told apart: {n} (the text: {TEXT_PLACEMENTS[q]}: "
          f"{'EQUAL' if n == TEXT_PLACEMENTS[q] else 'DIFFERENT'}); the values from the top as in the text (ASSERTED); "
          f"the largest value {vals[0]} at: {sorted({(r[1], r[2]) for r in top}, key=str)}; the second {vals[1]} at: "
          f"{sorted({(r[1], r[2]) for r in second}, key=str)}")
    if q == 11:
        assert {(r[1], r[2]) for r in top} == {("((11,1^10); 0)", (0, 0, None))}
    if q == 13:
        assert {(r[1], r[2]) for r in top} == {("((9,1^12); 0)", (0, 0, None))}
    if q == 17:
        assert {r[1] for r in top} == {"((5,1^16); 0)"} and {r[1] for r in second} == {"((3^2,1^15); 0)"}
        assert all(r[0] <= 12 for r in rows if r[1] not in ("((5,1^16); 0)", "((3^2,1^15); 0)"))
        assert all(r[0] == 20 for r in rows if r[1] == "((5,1^16); 0)") and all(r[0] == 18 for r in rows if r[1] == "((3^2,1^15); 0)")
    if q == 19:
        assert {r[1] for r in top} == {"((3,1^18); 0)"} and {r[1] for r in second} == {"((1^19); 2)"}
        assert all(r[0] == 0 for r in rows if r[1] not in ("((3,1^18); 0)", "((1^19); 2)"))
        assert all(r[0] == 6 for r in rows if r[1] == "((3,1^18); 0)") and all(r[0] == 4 for r in rows if r[1] == "((1^19); 2)")
    lo = sorted(tab.loose(q), key=lambda r: -r[0])
    # the loose values for 17 and 19 equal F(empty) except at ((4,2,1^15); 0)
    if q >= 17:
        assert all(sum(r[3]) == 0 or r[1] == "((4,2,1^15); 0)" for r in lo)
print("tabchk: every assertion held")
