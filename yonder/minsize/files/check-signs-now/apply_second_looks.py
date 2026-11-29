"""Round 32: the last changes to the short account, after the two second looks (report-evidence-2.md: R1, R2, R3 and the
offered one; report-visitor-2.md: which two places, the paragraph break, the table's words, an example for "wound back",
two sentences moved to "Where to read more", "on paper" at the table).  What is changed here has been read by nobody
but me.  Each old stretch must stand exactly once.  Run once."""
import io
def change(name, pairs):
    s = io.open(name, encoding='utf-8').read()
    for a, b in pairs:
        assert s.count(a) == 1, (name, s.count(a), a[:80]); s = s.replace(a, b)
    io.open(name, 'w', encoding='utf-8').write(s)
change('signs-now.md', [
 # the visitor: which two places; the paragraph break.  R1: which clock, and what the copying needs.
 ("A marking can be copied onto a clock twice as large; each mark then has two places to go, and at the new divisors the two places put its weight at opposite points of the circle. Call one place the mark's plus and the other its minus. Can the pluses and minuses be chosen so that the marks, with their signs, balance nowhere: at no divisor of the number of hours, 1 included? (With signs, the marks balance at 1 when there are as many minuses as pluses.) Call a way",
  "A marking can be copied onto a clock twice as large; each mark then goes either to its own hour or to the hour half a turn further on, and at the divisors that only the larger clock has, the two places put its weight at opposite points of the circle. Call one place the mark's plus and the other its minus.\n\nCan the pluses and minuses be chosen so that the marks on the old clock, each putting its weight where its plus or minus says, balance nowhere: at no divisor of its number of hours, 1 included? (With signs, the marks balance at 1 when there are as many minuses as pluses.) Call a way"),
 ("Two marks on a clock with an odd number of hours have four ways: two pluses or two minuses are good, a plus and a minus fail.",
  "Two marks on a clock with an odd number of hours have four ways: two pluses or two minuses are good, a plus and a minus fail. The copying needs the question only on clocks with an odd number of hours, where the copy has no new balance exactly when the signed marks balance nowhere; on clocks with an even number of hours the copying does not need it, and the exception told below takes nothing from the copying."),
 # R2, and the power-of-2 clause moved to "Where to read more"
 ("with 12 in place of 3.12; what it has accepted for the clocks whose number of hours is a power of 2 (2, 4, 8, …), the full account tells.",
  "with 12 in place of 3.12 (for 100 marks that says nothing, and for 10,000 at most 12 in 100)."),
 # the visitor: how the long-run numbers stand to the 3.12
 ("(More exactly: 0.5273… for odd numbers of marks, and a number between 0.9395 and 0.9433 for even ones.)",
  "(More exactly: 0.5273… for odd numbers of marks, and a number between 0.9395 and 0.9433 for even ones. These are for clocks with an odd number of hours and for the long run; the 3.12 holds on every clock and for every number of marks.)"),
 # the visitor: "on paper" at the table; left and right
 ("**For three to thirteen marks the worst case is known exactly.** The table gives, for each number of marks, the largest share of the ways that fail: some marking has that share, and no marking has more. Its first column is for clocks with an odd number of hours, its second for clocks with any number of hours.",
  "**For three to thirteen marks the worst case is known exactly**, on paper. The table gives, for each number of marks, the largest share of the ways that fail: some marking has that share, and no marking has more. The left-hand figures are for clocks with an odd number of hours, the right-hand ones for clocks with any number of hours."),
 ("The second column is twice the first. It cannot be more: Lean has accepted a proof that on any clock at most twice as many ways fail as fail for the same marks wound back onto the clock of the largest odd number that divides the number of hours.",
  "Each right-hand figure is twice the left-hand one (the percentages are rounded). It cannot be more: Lean has accepted a proof that on any clock at most twice as many ways fail as fail for the same marks wound back onto the clock of the largest odd number that divides the number of hours (for a clock of 12 hours, the clock of 3 hours)."),
 (" The percentages are rounded. The lines for nine to thirteen marks are of 29 November; who proved them and how they were checked is told in the paragraph kept in the next part and in sections 30 and 31 of the second working note named below.", ""),
 # offered: the two ends repeated
 ("more closely than between those two ends.", "more closely than between 0.9395 and 0.9433."),
 # "Where to read more": the two sentences moved here
 ("tells who found and proved what and how each was checked, up to the long run; of the lines for nine to thirteen marks it has only short additions.",
  "tells who found and proved what and how each was checked, up to the long run, and what Lean has accepted for the clocks whose number of hours is a power of 2 (2, 4, 8, …). Of the lines for nine to thirteen marks, which are of 29 November, it has only short additions: who proved them and how they were checked is told in the paragraph kept in the next part and in sections 30 and 31 of the second working note (named under \"For those who want to check\")."),
])
change('last-part-addition.txt', [
 ("Before that, a fresh instance read the short account as a visitor at the width of a phone, and another held it against the records, in two looks;",
  "Before that, a fresh instance read the page from its top down to the short account as a visitor at the width of a phone, and the account again after it was rewritten; another held the account against the records, in two looks, the second after it was rewritten. What was changed after those second looks nobody has read but me;"),
])
print('applied: the second looks')
