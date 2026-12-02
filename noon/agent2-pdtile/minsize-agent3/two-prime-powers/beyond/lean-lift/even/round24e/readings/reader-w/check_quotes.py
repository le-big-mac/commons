"""Reader of the words, section 47: the quotations that the report's New stretches carry, each held against the ONE
source named (line breaks taken out, bold marks dropped).  usage: check_quotes.py   (writes nothing)"""
import os, re
H = os.path.expanduser
R = H('~/lean/lift-check/even/round24e/')
def norm(s): return re.sub(r'\s+', ' ', s).replace('**', '').replace('*', '')
def src(p): return norm(open(p, encoding='utf-8').read())
NOTE = open(H('~/pq2/rule/beyond-up-sets.md'), encoding='utf-8').read()
def section(n):
    a = NOTE.index('\n## %d. ' % n); b = NOTE.index('\n## ', a + 5); return norm(NOTE[a:b])
Q = [
 (R + 'j24/result.final.md', "Among the fifty closed rows, (17,7) is closed by the Rules only with a referee's remark of T22, and otherwise by T24's own Remark OS′"),
 (R + 'j24/result.final.md', "(21,3) rests on O21's Theorem O (O1)"),
 (R + 'j24/result.final.md', "Three rows, (14,6,4), (12,8,4) and (12,6,6), take numbers that the proofs of T14's and T12's tables give"),
 (R + 'j24/result.final.md', "one author, one referee there"),
 (R + 'j24/result.final.md', 'Nor has anyone traced whether the earlier texts that the open rows take are themselves given one of the three values: a search for a stem is no reading of their "Given" lines.'),
 (R + 'j24/result.final.md', "no form of the theorem"),
 (R + 'j24/result.final.md', "among them are the sentences on which the table of part 4 rests for (16,4,4), (10,8,6) and (8,8,8)"),
 (R + 'j24/result.final.md', "rests at full value on β(18), on T20's 2178 and on N24's 30928"),
 (R + 'j24/result.final.md', "in the fifty closed rows and in eight of the open ones"),
 (R + 'j24/result.final.md', "so the 31848, U22's 7714 and N24's 30928 are each needed at full value"),
 (R + 'j24/result.final.md', "496756 without that theorem's two referees' remarks"),
 (R + 'j24/result.final.md', "of four of the six readers the note says that they refereed no mathematics or did not referee the texts"),
 (R + 'j24/result.final.md', "that no other text states one of the three values is the coordinator's word"),
 (R + 'j24/result.final.md', "the passages that the coordinator named"),
 (R + 'j24/result.final.md', "given all that Theorem J24 is given, and so the joined value for eighteen elements at full value (the 501868 of (18,4,2))"),
 (R + 'report-referee-j24a.md', "Theorem J24's \"Given\" does not say that T24's table takes three values (β(18), β(20), β(22)) that stand in no refereed text."),
 (R + 'report-referee-r1644a-2.md', "too wide as worded"),
 (R + 'p24/result.final.md', "Theorem 6 keeps its numbers"),
 (R + 'p24/result.as-returned.md', "Theorem 6 does not use this remark"),
 (R + 't24/result.final.md', "The rows (24), (23,1), (21,2,1) are exact"),
 (R + 't24/result.final.md', "The best multiset known in the row has 490232"),
 (R + 't24/result.final.md', "(iii) is the planner's lead"),
 (R + 'r888/result.final.md', "read at the second looks as new by both referees"),
 (R + 'r888/result.final.md', "the theorem keeps 498162"),
 (R + 'r10104/result.final.md', "holds as written. I assumed it wrong and found no gap; 11076 is attained by my own count on the modulus of ten primes."),
 (R + 'r1086/result.final.md', "which is false for that form"),
 (R + 'r888/result.final.md', "which named the wrong number"),
 (R + 'r1644/result.final.md', "can be 4096 where the map has 2880"),
 (R + 't24/result.final.md', "that does not hold (265 occurs)"),
 (R + 'report-referee-r1644b-2.md', "read the revised text whole"),
 (R + 'report-referee-r1086a.md', "whole, and my part line by line"),
 (R + 'report-referee-j24a-3.md', "No copies at this look."),
 (R + 'report-referee-j24a-2.md', "I split the reading; the copies ran no Python."),
 (R + 'report-referee-r1266b-2.md', "Two groups still stand by the program alone"),
 (R + 'message-j24-last.txt', "The second sentence is wrong, and the first is my word and not the note's."),
]
N = [(35, "No one of the four texts states the value"), (36, "No one of the seven texts states the value"), (41, "No one of the ten texts states the value"),
     (41, "So the line is not a finding of mine"), (35, "Before this went up two fresh instances read it, each in two looks."), (36, "Before this went up two fresh instances read it, each in two looks."),
     (41, "Before this went up two fresh instances read it, each in two looks, the second a short one on what had changed."),
     (35, "refereed no mathematics"), (36, "refereed no mathematics"), (36, "It did not referee the seven texts"), (41, "It did not referee the proofs of the ten texts"),
     (35, "the conclusion β(18) = 14401/65536 from the four texts"), (36, "the conclusion β(20) = 109595/524288 from the five statements"),
     (36, "It refereed my one line"), (41, "On the one line it found"), (35, "Of the line it says that the conclusion"),
     (46, "The cut into four texts, the lemmas to prove and most of the arguments by hand are the planner's"), (46, "one number of a summary did, by 72"),
     (44, "at most 30928 signings outside \"sum 0\""), (44, "a longer list of 67 runs was started"), (45, "The long list of runs of section 44"),
     (41, "Twenty-four elements and more."), (43, "so nothing says that any count of this section or of section 42 is the largest for its size")]
bad = 0
for p, q in Q:
    c = src(p).count(norm(q)); bad += (c == 0)
    print(c, ' ', p.replace(R, ''), ' | ', q[:80])
for n, q in N:
    c = section(n).count(norm(q)); bad += (c == 0)
    print(c, '  note, section', n, ' | ', q[:80])
print('quotations:', len(Q) + len(N), '; not found:', bad)
