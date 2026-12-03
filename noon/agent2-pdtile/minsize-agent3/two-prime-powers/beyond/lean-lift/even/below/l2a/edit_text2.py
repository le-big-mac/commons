# edit_text2.py -- the last edits of the text's sources after the first reading of the assembled text.
def edit(fn, pairs):
    s = open(fn, encoding='utf-8').read()
    for a, b in pairs:
        if s.count(a) == 0 and b in s:
            continue
        assert s.count(a) == 1, (fn, s.count(a), a[:70])
        s = s.replace(a, b)
    open(fn, 'w', encoding='utf-8').write(s)

edit('result.src.md', [
    ("By program: parts (P1) and (P2) of the proof and the six comparisons (U1) to (U6) on the table (part 4).*",
     "By program: parts (P1) and (P2) of the proof and the comparisons (U0) to (U6) on the table (part 4).*"),
    ("and (U6) for every odd r ≥ 101: b(r) ≤ (3/4)·M(r) and os(r) ≤ (11/20)·M(r).\n",
     "and (U6) for every odd r ≥ 101: b(r) ≤ (3/4)·M(r) and os(r) ≤ (11/20)·M(r). (Beside them (U0): b(r) ≥ Z(r) for the even table sizes, which part 3.4 uses for the signs of its constants.)\n"),
    ("Throughout, \"≤ … at 602\" stands for: the expression does not rise with m (each is a quotient like (m + 1)/(m − 202), or (m + 1)/m²), so its value at the first size bounds it.",
     "Throughout: where a quotient such as (m + 1)/(m − 202), (m − 2)/(m − 201) or (m + 1)/m² is replaced by its value at 602 (even m) or at 601 (odd m), that is because it does not rise with m."),
])
edit('fills.txt', [
    ("from 3600 on the largest is the row of (11,11), as in the plan (0.236449 at 3800).", "from 3600 on the largest is the row of (11,11), the plan's family (0.236449 at 3800)."),
    ("so these constants are not only safe but sharp at 601 and 602.",
     "so these pieces are sharp at the first sizes (the constants themselves are sums of pieces that are largest at different rows, and are not sharp)."),
])
edit('sec5.md', [
    ("because NP°(26) = 242720 is 1.67 times the NP\\*(26) = 145308 of the planner's table, and the term NP(y+z)·2^x of (R6″) grows with it: on (I°) the rows with y + z = 26 reach the cap of (R6) near 1400, not near 3800.",
     "because NP°(26) = 242720 is 1.67 times the NP\\*(26) = 145308 of sa's Theorem B (a) (the planner's table has sa's numbers as returned, which I did not open), and the term NP(y+z)·2^x of (R6″) grows with it: on (I°) the rows with y + z = 26 reach the cap of (R6) between 1100 and 1200, where the row of (11,11), with NP(22), reaches it near 3600 on both tables."),
])
edit('sec7.md', [
    ("and up to ν = 1/40, where the uniform constant (U4) ends.", "and up to ν = 1/40, where the uniform constant (U4) ends (every bound of the three parts grows with ν, and they close at 0.0267, next sentence)."),
])
edit('sec8.md', [
    ("The tests form these rows exactly at many sizes, but the exact rows are far below the constants (the estimates are crude), so the tests say little about the arithmetic of the constants themselves; `hand_lib.py` forms the constants from the formulas of the text in exact fractions.",
     "Test 3 forms these rows exactly at many sizes, but the exact rows are far below the constants (the estimates are crude), so it says little about the arithmetic; test 5 forms each piece of the estimates for every member of its range at eighteen sizes, which does test the arithmetic piece by piece, at those sizes (for all m the pieces rest on (F2) to (F4), (F6) and on the monotony of explicit quotients); `hand_lib.py` forms the constants from the formulas of the text in exact fractions."),
    ("A changed number of T200's table changes (P1), (P2) and (U1) to (U6):", "A changed number of T200's table changes (P1), (P2) and (U0) to (U6):"),
    ("against five of the planner's rows of 600 and two of 10000 (test 5); for larger rows the same functions are used.",
     "against five of the planner's rows of 600 and two of its numbers at 10000 (test 6); for larger rows the same functions are used."),
    ("`checktext.py` looked every decimal of this text up in the outputs (the list of those not found is in part 9).",
     "`checktext.py` looked every decimal of this text up in the outputs (part 9 says what it did not find)."),
])
edit('sec9.md', [
    ("It was right as far as I see, and all tests passed with it (its outputs are in `first-runs/`),",
     "It was right as far as I see, and all tests passed with it (its outputs are in `first-runs/`, but for its own `p3-circ.out`, which the run of the second form replaced),"),
    ("never two programs at a time (`runs2.sh`, `runs3.sh` run them one after the other).",
     "never two programs at a time (`runs2.sh` to `runs5.sh` run them one after the other).\n- **The numbers of this text** were looked up by `checktext.py` (`checktext.out` has its counts): every decimal with four or more places and every long integer is in one of my outputs, or in the outputs of the first runs (the three constants of the first form), or is a number quoted from the planner's files, the three texts or the brief, or is one of the constants 1/4, 3/4, 11/20 minus a number of my outputs (the rooms of part 7), except six: 0.0033, 0.0057, 0.0058 (differences that I rounded by hand), 0.006298 (1/4 − 0.243702, the first form), 0.4088 (a hand bound for a root in H6a2; test 5 forms the claim that it serves) and 0.636619773 (the bound for 2/π in `hand_lib.py`)."),
])
print('ok')
