"""one-off edit of the pieces in rev/ and of revise.py: R16a's two multisets were counted again by me (recount2.py);
the cut of Y by sums is the cut by kinds under (H) only."""
def sub(p, old, new):
    s = open(p, encoding='utf-8').read(); assert s.count(old) == 1, (p, old[:50]); open(p, 'w', encoding='utf-8').write(s.replace(old, new))
sub('rev/s_lemmaD.md', "referee z20a's count (`control_i20.out` in its folder), not counted again by me.",
    "referee z20a's count (`control_i20.out` in its folder), counted again by me with the kind decided on η itself (`recount2.py`: part 3).")
sub('rev/s_tests.md', "(\"Y_5\" in these lines means \"not of the kind E\"; for multisets that are not under (H) it is not the kind 5 of Lemma A.)",
    "(In these lines Y is cut by the differences of the class sums: \"Y_E\" if some difference lies in ΣE of its pair, \"Y_5\" if not. Under (H) that is the cut by kinds (Proposition 3). For the multisets that are not under (H), those of the lines of (14,4,2), of sixteen elements, of (16,2,2) with 8872 and of (10,6,4) with 31836, the two numbers have no such meaning; only |Y| has.)")
sub('rev/s_tests.md', "**What the referees counted and I did not count again:** the two multisets of R16a's Lemma I20 (c) (Lemma D's parenthesis); |W| = 127400",
    "**(H) is needed in Lemma D** (`recount2.py`): R16a's multisets B_X and B_Y, read from R16a's text, with the kind E decided on η itself (bad at some divisor of 1001 greater than 1), because (H) fails there and the sums do not tell the kind; the program asserts 10 signings of the kind E with 8 different parts on C_16 ∪ P for one of the two classes of two. Output (`recount2.out`):\n\n@@FILE:recount2.out@@\n\n**What the referees counted and I did not count again:** |W| = 127400")
sub('rev/s_part6.md', "(v) The counts of Remark 10 and of Lemma D's parenthesis are not mine and were not counted again by me.",
    "(v) The counts of Remark 10 are not mine and were not counted again by me. (vi) My test programs cut Y by the sums of the classes, which is the cut by kinds only under (H); referee z20a's programs decide the kind on η itself, and its numbers agree with mine.")
sub('rev/s_part8.md', "4 (Lemma D's last parenthesis): made as asked, in the referee's count ((H) is needed); not counted again by me.",
    "4 (Lemma D's last parenthesis): made as asked ((H) is needed); the referee's count, counted again by me (10 signings, 8 values).")
sub('rev/s_part8.md', "Programs added: `zparts.py`, `recount.py`,", "Programs added: `zparts.py`, `recount.py`, `recount2.py` (its first run stopped on its own assertion: I had cut Y by sums where (H) fails; mended to decide the kind on η itself), `rows_after.py`,")
sub('rev/s_part7.md', "; a count of my own for twenty-four elements; a recount of R16a's B_X and B_Y.", "; a count of my own for twenty-four elements.")
sub('revise.py', "outs = {'recount.out': rd('recount.out'),", "outs = {'recount.out': rd('recount.out'), 'recount2.out': rd('recount2.out'),")
print('patched')
