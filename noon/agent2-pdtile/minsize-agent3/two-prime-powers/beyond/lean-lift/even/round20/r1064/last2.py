r"""R1064: the last replacements after the two second looks.  Each referee's Old is asserted to stand exactly once in the
text at the second looks (result.as-at-second-look.md) and exactly once in the parts; my own bringing-up-to-date is keyed on
stretches that are asserted to stand exactly once in the parts."""
import glob
PARTS = ['part0.md', 'part1.md', 'ins-Aplus-statement.md', 'ins-Cprime-statement.md', 'st7.md', 'st8.md', 'st9.md', 'st-added.md', 'part2.md',
         'ins-Aplus-proof.md', 'ins-Cprime-proof.md', 'pf7.md', 'pf9.md', 'pf-added.md', 'part3.tpl', 'part3b.tpl', 'part3c.tpl', 'part4.md', 'part4b.md',
         'part5.md', 'part5b.md', 'part6.md', 'part6b.md', 'part7.md', 'part8.md']
frozen = open('result.as-at-second-look.md').read()
done = []
def rep(name, old, new, referee=True):
    if referee: assert frozen.count(old) == 1, ('not exactly once in the text at the second looks', name, frozen.count(old))
    hits = [(f, open(f).read().count(old)) for f in PARTS]
    hits = [(f, c) for f, c in hits if c]
    if name.startswith('part1-only'): hits = [(f, c) for f, c in hits if f == 'part1.md']
    assert len(hits) == 1 and hits[0][1] == 1, ('not exactly once in the parts', name, hits)
    f = hits[0][0]; s = open(f).read(); open(f, 'w').write(s.replace(old, new)); done.append((name, f))
rep('second O3a (statement 7), offered', "(12 below 219190; T20's row has 35558)", "(12 below 219190; T20's row has 35558, and 35236 in its final form)")
rep('part1-only: second O3b (statement 5), offered', "(T20's (R4) has 884)", "(T20's (R4) has 884; 850 in its final form, by its Remark R4′)")
rep('second O4 (Remark C8), offered', "with 10 the 8 here reads 10); (H).", "with 10 the 8 here reads 10); T12's (H).")
rep('second O5 (the "Given" list), offered', "Nothing of what any referee offers beyond the final texts is used.",
    "In the statements 1 to 10 nothing of what any referee offers beyond the final texts is used; the statements 11 to 19 are this text's two referees' own, written out here.")
rep('second O6 (part 3), offered', "the largest W(A) met is 552.", "the largest W(A) met is 552 in my runs (566 in the second referee's, on Z_105).")
rep('second O7 (statement 14), offered', "(T18: 8956; it was closed already, at 8984)", "(T18: 8956; the row was closed already, a row of eighteen being closed at 8984)")
print('%d further replacements made:' % len(done))
for n_, f in done: print('   %s  [%s]' % (n_, f))
