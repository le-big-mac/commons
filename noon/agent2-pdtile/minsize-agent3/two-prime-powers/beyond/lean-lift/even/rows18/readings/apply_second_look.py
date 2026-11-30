"""Section 35, after the second looks of the two readers (report-reader-words-2.md: A to F required, with what it
offers; report-reader-numbers-2.md: two required, with what it offers).  Run once, in the round's folder; then
make_pieces.py and build_sec35.py.  Nobody has read these changes as made.   usage: apply_second_look.py"""
import io
done = []
def rep_in(path, a, b, tag):
    s = io.open(path, encoding='utf-8').read()
    assert s.count(a) == 1, (tag, s.count(a), a[:70])
    io.open(path, 'w', encoding='utf-8').write(s.replace(a, b)); done.append(tag)
D, M = 'section-35.draft.md', 'make_pieces.py'
# ---- the words reader, required
rep_in(M, "had 0.55 for \\\"no gap\\\" where my rule says 0.85", "had 0.55 for \" + Q('S18', \"All three report no gap that changes a number of Theorem M or of the table\") + \" where my rule says 0.85", 'words A')
rep_in(M, "(the second referee has since read it: \" + Q('T18', \"holds as written\") + \").\",", "(the second referee has since read it; of its last step: \" + Q('X', \"holds as written, given Lemma N18 (b), (c), (d) and Lemma C18 (5) as stated (not my part) and the sentences of T12's Lemma N12\") + \").\",", 'words B')
rep_in(D, "so the pattern with one copy of k odd has overlap at least 4 times the number of such pairs (u, v).", "so the pattern with one copy of k odd has overlap at least 4 times the number of such pairs (u, v), the elements taken with multiplicity; this much is proved, in two lines of the reader's.", 'words C')
rep_in('index-line.txt', "none found a gap or a wrong number in a statement; on paper.", "at the first looks none found a gap or a wrong number in a statement (one clause of one statement was false as worded, and three sentences of remarks were false or said too much); on paper.", 'words D')
rep_in('owner-note.txt', "The other recounted every count with a program of its own, all as I had them,", "The other recounted with a program of its own the counts that I gave it (ten multisets, and twelve overlaps with their lifts), all as I had them,", 'words E and numbers (required): the numbers reader\'s wording of its own work')
rep_in('signs-status.txt', "one sentence of a remark overstated what a number needs", "three sentences of remarks were false or said too much, and three sentences outside the statements, on counts and tests, were wrong", 'words F (1)')
rep_in('signs-status.txt', "At the second looks each referee read as new what another referee of the same text had drawn; every such piece held.", "At the second looks each referee but one read as new what another referee of the same text had drawn; every such piece held, some with replacements that mend a proof or a wording of an added piece, none with a changed number of a statement. Two statements that referees of the first text drew, one of them the corollary on which the conditions of 5, of 7 and of 2835 stand, were read again by a referee who drew them and by no other.", 'words F (2)')
rep_in('signs-status.txt', "Two links are weaker than the rest:", "Some links are weaker than the rest:", 'words F (3)')
rep_in('signs-status.txt', "(a referee of that row has now read it with its proof).", "(a referee of that row has now read it with its proof), and two statements of the fifteen-element text, drawn by its referees, that stand under the first text's table.", 'words F (4)')
# ---- the numbers reader, required
rep_in('read35.draft.txt', "It did not read the proofs of the four texts. @@SECONDLOOKS@@", "Of the proofs of the four texts it read two short ones at their places (that of Corollary M′ and, at its second look, the assembly of the theorem on (14, 2, 2)) and no other. @@SECONDLOOKS@@", 'numbers (required): what it read of the proofs')
# ---- offered, taken
rep_in(D, "and one deal of the other five pairs): of each 378", "and one random deal of the other five pairs): of each 378", 'words, offered: random')
rep_in(M, "and the overlaps of the twelve multisets;", "and the overlaps of the twelve multisets (the rule for which of them can be lifted, and its test on 756 more, are the reader's of the numbers);", 'words, offered: whose the rule is')
rep_in(M, "and the referees who drew them read them again.", "and a referee who drew each read it again.", 'words, offered: one of its drawers')
rep_in('read35.draft.txt', "And it saw, proved in part and tested on 756 further multisets the rule told under", "And it saw, proved in part and tested on 756 further multisets, the rule told under", 'words, offered: a comma')
rep_in('owner-note.txt', "was read again only by the referees who found it", "was read again only by one of the two referees who found it", 'words, offered (owner note 1)')
rep_in('owner-note.txt', "a marking better than any search of mine had found", "a marking better than any search had found", 'words, offered (owner note 2)')
rep_in('owner-note.txt', "in each of the four sections before", "in each of the four sections on even numbers of marks before", 'words, offered (owner note 3)')
rep_in(D, "were read at the second looks by the referee who drew them alone, the first and the second,", "were read at the second looks only by a referee who drew them, the remark by the first and the corollary by the second,", 'numbers, offered: who read which')
rep_in(D, "117 have least overlap 0 and can be lifted,", "117 have least overlap 0 and so, by the criterion, can be lifted (the reader counted no lift of these, and found their overlaps by a transform that had agreed with its direct count for every pattern of the twelve),", 'numbers, offered: what was counted')
rep_in(D, "section 18's open point (a) holds for eighteen too, given the texts;", "section 18's open point (a) holds for eighteen too, given the texts (the first text's table is enough for it: already its 58392/262144 as returned is below 1/√18, since 58392²·18 = 61373261952 < 68719476736 = 262144²);", 'numbers, offered: the table is enough')
rep_in(D, "The signings of III outside N′(B) are at most 4·(572 + m_Q) ≤ 2320 (Lemma W; m_Q ≤ 8 counts signings of twelve of the elements)", "When the class of fourteen parts as (10, 2, 2), the signings of III outside N′(B) are at most 4·(572 + m_Q) ≤ 2320 (Lemma W; m_Q ≤ 8 counts signings of twelve of the elements; otherwise they are at most 4·570, and the row has at most 8966)", 'numbers and words, offered: the case of the theorem')
assert 58392 ** 2 * 18 == 61373261952 < 68719476736 == 262144 ** 2 and 14401 ** 2 * 18 == 3732998418 < 4294967296 == 65536 ** 2
print(len(done), 'replacements made:'); [print('  ', d) for d in done]
