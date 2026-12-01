"""R886, after the reports: the rest of edit_rev2.py (which stopped at a pattern of part6.md that I had typed with two stars too many; parts 1, 2, 3-b, 3-g, 4 were already changed by it). Run through the wrapper; computes nothing."""
def sub(name, pairs):
    s = open(name).read()
    for old, new in pairs:
        assert s.count(old) == 1, (name, old[:70], s.count(old)); s = s.replace(old, new)
    open(name, 'w').write(s)
N16NEW = "its first referee's argument, written out by T16's author; read since by that referee, by the second referee of R1244 (line by line, counts recomputed) and, by R1244's word, by R8's author; and now, line by line inside the proof it stands in, by the second referee of this text"
N14NEW = "its first referee's argument, written out by T14's author and read since by that referee; among later texts R14a's part 4 lists its proof among those its author read (the second referee's word); read now, line by line inside the proof it stands in, by the second referee of this text"
sub('part6.md', [
 ("The 96 and the 70 are that remark's, which by T16's own word no referee but the one who drew it has read; R884 takes it as given in the same way.", "The 96 and the 70 are that remark's: " + N16NEW + " (changed after the second referee's report, its change 1: as returned this said, after T16's own older word, that no referee but the one who drew it had read it); R884 takes it as given in the same way."),
 ("Remark N14′** (22), read by no referee but the one who drew it.", "Remark N14′** (22): " + N14NEW + "."),
 ("The proof is R866's word for word with other constants;", "The first referee of this text has held L6 and L8 against K6 and S8 and read the cases that L8 proves again (its change 4); I have not. The proof is R866's word for word with other constants;"),
])
sub('part7.md', [
 ("(Remark X: between 128524 and 130704)", "(Remark X: between 128524 and 130704; 130638 with Lemma S886⁺)"),
 ("- Not done: the like of R866's Remark L1 (who can have more than 16096 triples);", "- Not done as returned, done since by the first referee (Remark R, added after the reports): the like of R866's Remark L1 (who can have more than 16096 triples). Still not claimed:"),
 ("as (14,2,2,2,2) is the better list in this row once the second level of 5 is counted;", "as the best multiset met in this row has (14,2,2,2,2) and gains by its second level of 5;"),
])
sub('part5.md', [
 ("Counting by a given part on one class is also the method of R866's Lemma S866 (c) and of T20's Lemma S884 (its second referee's).", "Counting by a given part on one class is also the method of R866's Lemma S866 (c) and of T20's Lemma S884 (its second referee's); and, by R884's own bracket, its count is \"the same kind of count as R10's Lemma W (2)\", while R1244's Lemma W16 (2) is given the same clauses of Lemma N16: I opened neither R10 nor that lemma, and nobody has held them against Statements U14 and U16 (added after the second referee's report, its change 4 (d))."),
])
print('parts 5, 6, 7 edited')
