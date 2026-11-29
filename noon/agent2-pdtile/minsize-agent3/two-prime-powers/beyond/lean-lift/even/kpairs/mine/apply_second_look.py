"""agent3, 29 November 2026.  The ten replacements of the combination's referee's second look, word for word, in the
template and in the two small files that fill its marks; and its two sentences for the marks of the second look.
Run once in kpairs/, then build_combination.py."""
def sub(path, pairs):
    t = open(path).read()
    for a, b in pairs:
        assert t.count(a) == 1, (path, t.count(a), a[:70])
        t = t.replace(a, b)
    open(path, 'w').write(t)
sub('combination-pairs.template.md', [
 # 1 (the referee's own first report's wording)
 ("for K_3(D) := K_same(D) − K_same(D mod M_0).",
  "for K_3(D) := K_same(D) − K_same(D mod M_0), M_0 being the largest divisor of the modulus that is prime to 3."),
 # 2 (the referee's own first report's sentence)
 ("P3's statement 7 ends \"and s itself in every row\"",
  "P3's statement 7 (a) ends \"and s itself in every row\""),
 # 3 (the referee's own suggested words)
 ("and by a program of P3's referee, by its report written from the texts' formulas, with the four constants taken from P3's `parts.out`",
  "and by a program of P3's referee, whose table is, by its report, \"Written from the texts' formulas\" (the part that checks the three conditions, `p3check.py`, is named in neither of its reports), with the four constants taken from P3's `parts.out`"),
 # 4 (the referee's own suggested words)
 ("P1's Theorem 1 by the third text's road with a new Lemma X;",
  "P1's Theorem 1 by the third text's road, with Lemma X in the place of the theorem quoted there (of Lemma X, by P1's §5, \"(b) is known with another proof\", the recursion is `quarter/one`'s, and P1's are \"the solution of the recursion for p ≥ 5 and statement (c)\");"),
 # 5 (my sentence)
 ("(κ at twelve places, κ_3 = 0.176773, the binding row and, where that is not (2, 2), its route R, the last two columns to within 10⁻⁹) and that the referee's program finds (C1) to (C3) true.",
  "(κ at twelve places, κ_3 = 0.176773, the binding row, the last two columns to within 10⁻⁹), that a binding row other than (2, 2) is by route R in the referee's program's output, and that the referee's program finds (C1) to (C3) true."),
 # 10 (my sentence)
 ("I ran both at the values needed here, and the two agree in every line.",
  "I ran both at the four values that P3's text does not have and the referee's program also at 0.014671 (for that line P3's side is P3's own run), and the two agree in every line."),
])
sub('mine/checked.txt', [
 # 6 (my sentence; a limit of the referee's left out)
 ("and the number before rounding is 0.009270180645395.",
  "and the number before rounding is 0.009270180645395 (by a rerun of P2's own programs with more digits, \"not an independent computation\"; P2's referee's copy had recomputed 0.009270180645)."),
 # 7 (my sentence; who did what)
 ("The rows (2, 2), (6, 10), (6, 6) and (2, 10) it worked out by hand at s = 0.009271.",
  "The program, the five lines and the comparison are its copy's and are carried on that copy's report; the referee itself worked out the rows (2, 2), (6, 10), (6, 6) and (2, 10) by hand at s = 0.009271, the last line of §4."),
 # 8 (my choice of quotation; and a limit of the referee's first report narrowed)
 ("The only cross-check is the row-by-row agreement with the P3 referee's separately typed table.\";",
  "The only cross-check is the row-by-row agreement with the P3 referee's separately typed table.\" Of the four constants, taken from P3's `parts.out`: NO3 + R1S + REST equals E1's U_1* exactly; for R1A, on which the first two lines of §4 and Theorem V′ turn, its first report had only that NO3 + R1A + REST lies below W2's 0.0218474, and at its second look it found that sum equal to W2's own printed sum (`kwall/w2/sums_p4.out`) to fifteen places;"),
 # 9 (my sentence)
 ("one took the numbers, one the credits and two items on the statements, itself the joints and the rest",
  "one took the numbers, one the overclaims and credits and two items on the statements, itself the joints and the rest of the statements"),
 ("@@CHECKED2@@",
  "\n- *At its second look* the referee compared, by a program of its own, the fourteen \"Given\" lines of §2 with the three final texts (each word for word, to the end of its line) and every quotation of its report in the Status and in this section with the report as saved (word for word, bold marks aside), found the rebuilt table of §4 equal to the one it had refereed in every number, checked the runs named under \"Mine\" against the files, and found the sum behind T3A equal to W2's own printed sum to fifteen places; it reran no table program and read of the three texts only the lines it looked up. Its ten replacements (`report-referee-combination-2.md`: four correct words that it had itself suggested at its first look, six are to sentences of mine, three of those restoring a limit of its report) are made; it has not read them as made."),
])
sub('mine/status.txt', [
 ("@@STATUS2@@",
  "The referee read the changes at a second look: pass with sentences to replace; all seven changes are in and right, and no statement, number or step of §1, §3 or §4 is changed beyond them; its ten replacements, four of which correct words that it had itself suggested, are made, and it has not read them as made."),
])
print('applied')
