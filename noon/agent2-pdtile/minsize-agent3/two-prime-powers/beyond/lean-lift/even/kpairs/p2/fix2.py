s = open('edit_after_referee.py', encoding='utf-8').read()
def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:70]); s = s.replace(old, new)
# (a) one entry for section 2.2
i = s.index('rep("7", "§2.2, the bracket after the proof",'); j = s.index('rep("7", "§5, the item on Lemma J, the bracket on the factor')
s = s[:i] + '''rep("7 and offered, first", "§2.2, the bracket after the proof (the two halves: change 7; the converse: offered)",
    "(For p = 3 this is the first text's criterion for silence, §6b.)",
    "(The zero-block half is, for p = 3, the first text's criterion for silence, §6b; the half for the other blocks is the parity line of its §5, \\"n^c_y ≡ u_c for all y\\".) *The converse.* Let NS(p, a) hold. Sign every subclass of a block other than the zero block, and every subclass of the zero block other than the class of 0, so that its sum is 1 if it holds an odd number of elements and 0 if an even number. By NS (1) every block c ≠ 0 has equal subclass sums; by NS (2) the zero block has the common sum w ∈ {0, 1} with w ≡ F_o; so v_(p^a) exists and v ≡ r by (5.1). (In my runs every pair (D, p^a) with NS had such a signing: 10,889 pairs in the exhaustive run, 10,313 and 25,609 in the planted ones, the lines \\"NS true and the level not silent\\" of the outputs.)")
''' + s[j:]
i = s.index('rep("offered, first", "§2.2, after the bracket (the converse)",'); j = s.index('rep("offered, second",')
s = s[:i] + s[j:]
# (b) no bold inside the quotations of the three copies
rep('rl("- **Main copy:**") + "\\" \\"" + rl("- **Copy A:**") + "\\" \\"" + rl("- **Copy B:**") + "\\" Its verdict',
    'rl("- **Main copy:**").replace("**", "") + "\\" \\"" + rl("- **Copy A:**").replace("**", "") + "\\" \\"" + rl("- **Copy B:**").replace("**", "") + "\\" Its verdict')
# (c) the comparison with my ratios
rep("(mine: 128/4097, about 1/32; 8192/442449 = 0.018515…; 4096/294957 = 0.013886…): nothing nearer than mine.",
    "against my 128/4097 = 0.031242…, 8192/442449 = 0.018515… and 4096/294957 = 0.013886…: the same to within 0.00001, the first two a little nearer than mine, and the second of them is the case that the report says was not recounted from the definitions.")
# (d) section 4, the second text
rep("for statement 3 (b) only; after the referee's report its statement, its lemma on the chain and its proof were read again as a theorem to be quoted; the proof of Proposition P, on which it rests, not read.",
    "for statement 3 (b) only (its statement, its lemma on the chain with the proof, and its own proof read; the proof of Proposition P, on which it rests, not read).")
# (e) the date of the reading
rep("has read the text as it was returned (`../report-referee-p2.md`;", "has read the text as it was returned, on 29 November 2026 (the date of its report file, `../report-referee-p2.md`;")
# (f) what is changed, said exactly
rep("No statement's number, no constant and no proof step is changed beyond what it required** (the added line of Lemma J′, the side clause of Lemma J, the withdrawn sentence on the pattern 25).",
    "No number of a statement, no constant and no step of an existing proof is changed.** Added to statements and proofs: the line for case (β) in the proof of Lemma J′ and the corrected side clause of Lemma J (both required), and the converse in Lemma J (i) with its proof in §2.2 (offered by the referee; not used in Theorems 1 and 2). Withdrawn: one sentence on the pattern 25.")
# (k) labels of the entries
rep('out += ["- **Change %s; place: %s.**" % (num, place),', 'out += ["- **%s; place: %s.**" % (("Change " + num) if num[0].isdigit() else num[0].upper() + num[1:], place),')
# (l) statement 3 (b): what was read
rep("What I read of it, after the referee's report: its statement, its lemma on the chain with the proof, and its proof, which is four sentences on top of Proposition P; the proof of Proposition P I did not read.)",
    "What I read of it, the statement and the lemma on the chain once more after the referee's report: its statement, its lemma on the chain with the proof, and its own proof, a few sentences on top of Proposition P; the proof of Proposition P I did not read.)")
# change 7: six sequences are not a case of W2's statement
rep("For six and seven sequences that bound is 1025/2097152 and 1025/8388608;", "Read for six and seven sequences, the bound of its proof is 1025/2097152 and 1025/8388608;")
open('edit_after_referee.py', 'w', encoding='utf-8').write(s); print("fixed")
