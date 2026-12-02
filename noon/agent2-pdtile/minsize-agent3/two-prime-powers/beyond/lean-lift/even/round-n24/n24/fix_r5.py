"""after the referees' reports: one sentence of part0.md made exact; the family `heavy` run again with the present numbers is quoted in part3b.md"""
def rep(name, pairs):
    s = open(name).read()
    for old, new in pairs:
        assert s.count(old) == 1, (name, old[:70], s.count(old)); s = s.replace(old, new)
    open(name, 'w').write(s)
rep('part0.md', [
 ("(the plan's other inputs there, |Z(C)| ≤ 32256 and |S| ≤ 8206, are its own and open)", "(the plan's other inputs there are not mine: |Z(C)| ≤ 32256, which it marks \"IF that is the truth\", and |S| ≤ 8206)"),
])
rep('part3b.md', [
 ("**Not run again with the present numbers:** the families of (3) and the searches of (5).",
  "**Run again with the present numbers:** the family `heavy` of (3) on Z_1925 (`test24.py` unchanged; it asserts `pure5` between p and p + t and |N′| ≤ p + t + t″ + 2056 with the present t and t″, which tests Proposition T24 (c) on a modulus with 25; for a class of twelve this is t″ weaker than Proposition P24 (ii), which mode S asserts):\n\n```\n@@T:test-heavy-1925-after.out@@\n```\n\n  **Not run again:** the other families of (3) and the searches of (5)."),
])
print('ok')
rep('part2c.md', [
 ("the report bounds T″ \\ A(B) there by 48 and 64 through the kinds of (ε|D, −ε|Q); not checked.",
  "the report bounds T″ \\ A(B) there through the kinds of the signing (ε|D, −ε|Q) by Fact E16 and Lemma N18 (a) (in its words: \"at most 16, 32, 16 signings for the fourteen list and 30, 16, 14 for the sixteen list\" of the kind 7, and the kinds 11 and 13 \"number at most 48 (fourteen) and 48 or 64 (sixteen)\"; \"the tightest is 2008 + 48\"); not checked by me."),
])
print('ok 2')
