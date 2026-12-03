# edit14.py : sentences elsewhere that still told the state before the revision (run once)
p = 'text26.src.md'
s = open(p, encoding='utf-8').read()
reps = [
 ("3. **Statement 4 of R** was added at R's first revision and read at short second looks; its clause (Halves) was changed afterwards and that change is unread. The table uses of that change only \"all numbers even, so every half is whole\", which my program asserts for its own numbers.",
  "3. **Statement 4 of R** was added at R's first revision and read at short second looks; its \"Given\" (what the clause (os) takes) and its clauses (Halves) and (At twenty-four) were changed afterwards, and by R's words those changes are unread. The table uses the clause (os) as it stands (the pair (O(r), os(r)) with os(r) ≤ O(r), \"the smaller for each size\"), and of the changed (Halves) only \"all numbers even, so every half is whole\", which my program asserts for its own numbers. (Changed after the reports: referee tb's change 4; as returned this item named (Halves) alone.)"),
 ("4. **The choice of os below 23** (\"the smaller for each size\") takes (O6) and Remark O7 at the sizes 15 to 23; with T24's numbers instead nothing in (a), (b) changes.",
  "4. **The choice of os below the start** (\"the smaller for each size\") takes (O6) and Remark O7 at the sizes 15 to 23 in (II) and at 15 and 17 in (I); in (II), with T24's numbers instead nothing in (a), (b) changes (for (I) that variant was not run; with no os given at all its numbers are the same)."),
 ("the room is 0.39 per cent at 36. J is given Theorem V (a),", "the room is 0.39 per cent at 36 in (II) and smaller still at 38 in (I) (item 0). J is given Theorem V (a),"),
 ("*Odd r:* NU(r) = U(r) is a bound by Statement 3.",
  "*Odd r:* NU(r) is a bound: U(r) by Statement 3 for r ≥ 25, and in (I) the NU(r) of the \"Given\" for r = 19, 21, 23."),
 ("*Even m:* NP(m) is a bound by (J3);", "*Even m:* NP(m) is a bound, by (J3) for m ≥ 26 and in (I) by the \"Given\" for m = 18, …, 24;"),
 ("X(m)²·m < 4^m is checked in integers for the seven sizes (`table26.out`, the line \"X(m)^2 * m < 4^m\");",
  "X(m)²·m < 4^m is checked in integers for the seven sizes (for X_II: `table26.out`, the line \"X(m)^2 * m < 4^m\"; for X_I: `formc26.out`, the line \"all seven close\", and an assertion of `asmadd26.py`);"),
 ("**X(m)** = Z(m) + the largest row's number (even m).",
  "**X(m)** = Z(m) + the largest row's number (even m); X_I(m) and X_II(m) are the X(m) of statements (I) and (II), and b_I(r), os_I(r) the numbers of (I)."),
]
for a, b in reps:
    assert s.count(a) == 1, a[:60]
    s = s.replace(a, b)
s = s.replace("`edit10.py` to `edit13.py` (the pieces and scripts of the revision)", "`edit10.py` to `edit14.py` (the pieces and scripts of the revision)")
open(p, 'w', encoding='utf-8').write(s)
print('edited')
