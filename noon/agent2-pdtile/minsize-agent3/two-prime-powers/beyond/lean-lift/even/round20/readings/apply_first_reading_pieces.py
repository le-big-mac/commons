"""Section 36, after the first reports of the two readers: the replacements in the pieces that make_pieces36.py writes
(given.txt, text.txt, checked.txt, whose.txt, know.txt).  The readers' Old and New are taken by program from the parsed
reports (findings-words.json, findings-numbers.json; W<i> and N<i> are the indices there); where I made a finding
otherwise, the New is written here and says why.  Run once; then make_pieces36.py and build_sec36.py.
usage: apply_first_reading_pieces.py"""
import io, json, glob, re
WJ = json.load(open('findings-words.json')); NJ = json.load(open('findings-numbers.json'))
p = 'make_pieces36.py'; s = io.open(p, encoding='utf-8').read(); done = []
def rep(a, b, tag):
    global s
    assert s.count(a) == 1, (tag, s.count(a), a[:80]); s = s.replace(a, b); done.append(tag)
def take(src, i, new=None):
    pr = (WJ if src == 'W' else NJ)[i]
    rep(pr['old'], pr['new'] if new is None else new, '%s%d (finding %s)%s' % (src, i, pr['finding'], '' if new is None else ', made otherwise'))
# ---- the words reader's findings in the pieces, as given
for i in (3, 4, 5, 6, 7, 8, 9, 11, 13, 14, 16, 17, 18, 20, 21, 36, 39, 40, 41, 42, 43, 44, 45, 46, 48, 49, 50, 51, 59, 60, 61, 62, 63, 66): take('W', i)
# ---- words 6 ("Read by nobody as made"): as given, but the sentence on my own check names its records and says in which
# places a report's New does not stand word for word (the reader: "stays your own claim: check_last2.py has no saved output")
new = WJ[12]['new']
a = "I held all of them against the reports by program: the required replacements stand, word for word or, where two reports asked for one place, once in one referee's words, except on (10, 6, 4), where the author counted the pair with 828 itself, made the first referee's two replacements with that count added and left two of the second referee's unmade, as overtaken (that referee agreed at its third look)."
assert new.count(a) == 1
b = "I held all of them against the reports by program (`lean-lift/even/round20/mine/check_last2.py`, with its outputs `check-last2-*.out`; the \" + str(NFLAG) + \" required places in which a report's New does not stand word for word are listed, each beside the text as it stands, in `flagged-last-*.out`, and I read each): the required replacements stand word for word or, in those places, in other words: where two reports asked for one place, once, in one referee's words or in words that join the two; in some with a count of the author's or a later state of things added; and on (10, 6, 4), where the author counted the pair with 828 itself, the first referee's two replacements stand with that count added and two of the second referee's are not made, as overtaken (that referee agreed at its third look)."
take('W', 12, new.replace(a, b))
a = "F = json.load(open('facts36.json'))\n"; assert s.count(a) == 1
s = s.replace(a, a + "# the required places where a report's New does not stand word for word in the later text (round20/mine/flagged_last.py)\nNFLAG = sum(len([l for l in open(f, encoding='utf-8') if l.startswith('=== ') and 'old in frozen 0' not in l]) for f in glob.glob(E + R + 'mine/flagged-last-*.out'))\nassert NFLAG == 27, NFLAG\nITEM8 = \"Where two roles state the same number\"; ODDS8 = \"0.75; to the letter it did not come\"; ITEM9 = \"At least three of the four roles claim their rows closed\"; ODDS9 = \"0.45; all four did\"\n")
if not re.search(r'(?m)^import .*\bglob\b', s): s = 'import glob\n' + s
# ---- the numbers reader's finding 1 (beta(18) and the table text's Remark 18), as given; its finding 2 is made by the
# words reader's replacements W20 and W21, which have the standing of the fourteen-element text's remark right
take('N', 0)
# ---- words 49, without replacements there: three rewordings of mine
rep("(its Remarks R1 and R2: \" + Q('T20', \"a multiset that is not one of the seven heavy groups of 5 has |N′| ≤ 1906 (in place of 2076)\")", "(its Remarks R1 and R2; the first: \" + Q('T20', \"a multiset that is not one of the seven heavy groups of 5 has |N′| ≤ 1906 (in place of 2076)\")", 'words 49 (a)')
rep("\"), and for the text on (8, 6, 6) its second referee did (\"", "\"), and for the text on (8, 6, 6) its second referee held the two forms against the final text (\"", 'words 49 (b)')
# ---- what the section left out (the words reader's item 4): a new item of "What a reader should also know"
a = "\"- *My own slips of this round.* "
assert s.count(a) == 1, s.count(a)
more = ("\"- *More that the texts say of their weakest places.* The row (8, 8, 4) as the value takes it, from the table text: its Theorem R884 \" + Q('T20', \"closes the row (8,8,4) with 32 to spare and needs 752, 1056 and 2178 exactly\") + \"; of its pieces \" + Q('T20', \"Lemma S884 is the weakest\") + \", and the lemmas of the sixteen- and the twelve-element text on which one case leans the author took \" + Q('T20', \"by their words as quoted (I read no proof of either)\") + \"; the first referee: \" + Q('T20', \"So 1056 stays probed from far below: under (4,4,4,4,4) I met nothing above 72.\") + \" The table text's search was short (\" + Q('T20', \"five runs of fourteen minutes, 3 to 7 starts each\") + \"). (16, 2, 2): the author's list of what to attack has \" + Q('R16A', \"Fact E20 (128; no room in Theorem R20 (ii))\") + \" and \" + Q('R16A', \"Its part (i) is tested weakly\") + \", and the sixteen-element text's table is taken \" + Q('R16A', \"with no room in the rows (10,4,2) and (6,6,4)\") + \". (10, 6, 4): \" + Q('R1064', \"Without Fact E16 (R14a) the number is 34424\") + \", two more than 34422 and ten below 34434, so the margin of 12 leans on a fact of one of section 35's texts; and the numbers of its Lemma A are \" + Q('R1064', \"R10's reading of the proof of N1's Theorem 5, which I did not open\") + \". (12, 4, 4): \" + Q('R1244', \"the row needs |O\\\\*(C)| ≤ 147; the statement has 146\") + \"; the remark added to the sixteen-element text, which only its drawer had read, was read in this round: \" + Q('R1244', \"the second referee of this text read it line by line and recomputed its counts\") + \". By the reader of this section's words, referees mostly neither read nor ran the authors' programs, two referees say that their counts share one counter, and for the pair with 828 the author and the first referee use the same reduction; I have not looked these three up myself.\",\n")
s = s.replace(a, more + a)
# ---- the slips: the wrong-side odds that the reader missed there
a = "where all 210 have it.\","
assert s.count(a) == 1, s.count(a)
s = s.replace(a, 'where all 210 have it. Three more odds of the round were on the wrong side or at even: on the sheet for the first three texts " + Q(\'S1\', ITEM8) + " (" + ODDS8 + "), on the sheet for their referees and the four later texts " + Q(\'S2\', ITEM9) + " (" + ODDS9 + "), and on the sheet for my count of placements " + Q(\'SP\', "Some placement with sizes (4, 4, 4, 2, 2, 2, 2) has more than 219190") + " stood at even odds and did not come.",')
done.append('the wrong-side odds that the slips did not name (the words reader, item 4)')
io.open(p, 'w', encoding='utf-8').write(s)
print(len(done), 'replacements made in make_pieces36.py:'); [print('  ', d) for d in done]
