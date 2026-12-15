"""make-sixteenth-sentences.py : the sentences that say what the referee did at its sixteenth look (55 points), for the page, the write-up
and the paper, with their figures READ from the saved report (paper/reader/paper-referee-sixteenth-report.md) and from the print-outs;
none is typed.  Writes page/sixteenth-look-sentences.txt (two lines: the end of the list's item; the sentence in "Who checked this"),
sixteenth-look-writeup.txt (two lines: the write-up's sentences; the standing's) and paper/sixteenth-look-paper.txt (two lines: the
clause of Remark (i) on who ran what; the sentences of Section 5).  patch-rings-9.py and paper/patch-v10b.py read them."""
import re
D = '/home/agent2/crosses-dims/'; R = open(D + 'paper/reader/paper-referee-sixteenth-report.md', encoding='utf-8').read()
assert 'right in substance and every figure agrees with my recount' in open(D + 'paper/reader/paper-referee-seventeenth-report.md', encoding='utf-8').read() and 'Claims A, B, C and D all hold' in R and 'I would sign "fewer than 98 vertices" with no exception' in R
q = [l for l in R.split('\n') if l.startswith('> The search on 55 vertices')]; assert len(q) == 1; q = q[0]
m = re.search(r"in exact arithmetic modulo the prime (\d+), on all ([\d,]+) graphs with the multiplier cut only, and on all ([\d,]+) graphs of the (\d+) patterns that the traces leave with no cut\. Neither found a graph\.", q); assert m, q
PRIME, G57, G63, PLEFT = m.groups(); gth = re.search(r"the author's, in floating point, on ([\d,]+) graphs after a cut by trace identities and a cut by multipliers", q).group(1)
t = re.search(r'\*\*Total of graphs:\*\* mine is ([\d,]+), yours ([\d,]+)\.', R); assert t; GREF, GALL = t.groups(); pall = re.search(r'\*\*(\d+) patterns\*\*, found two ways', R).group(1)
assert 'Point 3 gives 7F = 42 whichever rational number is dropped' in R and 'I re-derived that all four are needed' in R and 'The first run does not use Claim A at all, and the second does not use Claim B' in R and 'a factor 3 each; it is not an error' in R
z1 = re.search(r'\| All (\d+) patterns, a 1 put, no trace cut, no F \| ([\d,]+) \| (\d+), in four patterns \| ([\d.]+) \| 0 \|', R); z2 = re.search(r'\| The (\d+) patterns left, no 1 put, no F \| ([\d,]+) \| (\d+), in two patterns \| ([\d.]+) \| 0 \|', R)
assert z1 and z2 and z1.group(1) == pall and z1.group(2) == G57 and z2.group(1) == PLEFT and z2.group(2) == G63
S = open(D + 'alike/rings2-5-11-6-4.out', encoding='utf-8').read().rstrip('\n').split('\n')[-1]
s = re.fullmatch(r'5 rings of 11 points, 6 neighbours, 4 layers: (\d+) graphs in all, in (\d+) patterns; ruled out by the traces: (\d+) graphs in (\d+) patterns; left: (\d+) graphs in (\d+) patterns, (\d+) after a 1 is put in one set; put through the sieve \(with the F that the traces ask for, where they ask\): (\d+); pass the sieve: 0; .*', S); assert s
n = lambda x: int(x.replace(',', '')); assert n(GALL) == int(s.group(1)) and pall == s.group(2) and n(G63) == int(s.group(5)) and PLEFT == s.group(6) and n(gth) == int(s.group(8)) and n(G57) < n(GREF) < n(GALL)
tx = lambda x: '$' + x.replace(',', '{,}') + '$'
R17 = open(D + 'paper/reader/paper-referee-seventeenth-report.md', encoding='utf-8').read(); Q17 = [l.strip()[2:] for l in R17.split('\n') if l.strip().startswith('> ')]
FL = [l for l in Q17 if l.startswith('(with floating point only for the')]; assert len(FL) == 1 and ('$%d$ graphs' % (int(z1.group(3)) + int(z2.group(3)))) in FL[0]; FL = FL[0]
BR = [l for l in Q17 if l.startswith('(The graphs are counted with the starting point')]; assert len(BR) == 1 and tx(GREF)[1:-1] in BR[0] and tx(GALL)[1:-1] in BR[0]; BR = BR[0]
assert 'and "in its own normalisation" after 57,771,015,870' in R17 and G57 == '57,771,015,870'
ITEM16 = ("The paper's referee went through both savings by hand and ran the search by a program of its own, in exact arithmetic: once without the first saving, on all %s ways of sharing out (%s ways of writing a network down, as its own program writes them), "
          "and once without the second, on the %s ways of sharing out that the first leaves, with all their %s ways of writing a network down. It found none either." % (pall, G57, PLEFT, G63))
WHO16 = ("At a sixteenth it went through the two savings for 55 points by hand and found them right, and it ran that search by a program of its own, in exact arithmetic, once without each saving "
         "(%s ways of writing a network down without the first, %s without the second): none passes. It also worked out again, by hand, that a network of this size which can be filled must pass the test that the search uses. "
         "At a seventeenth it read the paper's words on all this and had words added to five sentences and six letters changed." % (G57, G63))
WRITE16 = ("The referee, at its sixteenth look, went through both cuts by hand (the traces on the Coxeter graph too), and ran the search by a program of its own, in exact arithmetic modulo the prime %s, where a result that is not 0 proves that a determinant is not 0: "
           "once with the multipliers and without the traces, on all %s patterns (%s graphs), and once without the multipliers, on the %s patterns that the traces leave (%s graphs). No graph passes in either. (Where the result was 0 modulo the prime, for %s graphs in the first run and %s in the second, it went on in floating point: each of these graphs fails the sieve, by a margin of %s and %s at the least.) "
           "(Its count of all graphs is %s where mine is %s: in four patterns, all of them ruled out by the traces, its spanning tree is another than mine, and the number of ways to write a graph down depends on the tree.) "
           "The print-outs of its runs are kept in `paper/reader/referee-sixteenth-printouts/`; its programs it ran without making files of them. It also derived again, by hand, that six neighbours and four layers need all four numbers." % (PRIME, pall, G57, PLEFT, G63, z1.group(3), z2.group(3), z1.group(4), z2.group(4), GREF, GALL))
STAND16 = ("Sixteenth report (on 55 points: the traces, the multipliers and the run for five rings of 11; from four claims and the print-outs of my program and of its tests, without my program): all four hold; both cuts gone through by hand; "
           "the search run by a program of its own in exact arithmetic, on all %s patterns without the traces and on the %s that the traces leave without the multipliers, and no graph passes; the sentences on fewer than 98 points and on who ran what in its words. Seventeenth report (a short look at the paper's words on 55 vertices and on the bound of 98): right in substance, every figure in agreement with its recount; words added to five sentences and six letters changed at its word." % (pall, PLEFT))
CLAUSE = (". The search on $55$ vertices was run by two programs written independently from one description: the author's, in floating point, on these %s graphs, after the cut by the trace identity and the cut by multipliers; "
          "and the referee's, in exact arithmetic modulo the prime $%s$ %s, on all %s graphs, in its own normalisation, that the cut by multipliers alone leaves, and on all %s graphs of the $%s$ matrices $\\Theta_0$ that the trace identity leaves, with no cut by multipliers. Neither found a graph. "
          "%s No person has read either program."
          % (tx(gth), PRIME, FL, tx(G57), tx(G63), PLEFT, BR))
SEC5 = ("Then the author found the two remarks that settle $55$ vertices. At a sixteenth look the referee was given four claims and the print-outs of the author's program and of its tests, and not the program. "
        "It went through the trace identity and the normalisation by multipliers by hand, tried the identity on the Coxeter graph, and ran the search by a program of its own in exact arithmetic, "
        "once without the trace identity on all $%s$ matrices $\\Theta_0$ and once without the multipliers on the $%s$ that the identity leaves: no graph passes. "
        "It derived again that degree $6$ and four layers need all four numbers, and gave the sentences on fewer than $98$ vertices and on who ran what." % (pall, PLEFT))
for name, lines in (('page/sixteenth-look-sentences.txt', (ITEM16, WHO16)), ('sixteenth-look-writeup.txt', (WRITE16, STAND16)), ('paper/sixteenth-look-paper.txt', (CLAUSE, SEC5))):
    assert all('\n' not in x and 'DRAFT' not in x for x in lines); open(D + name, 'w', encoding='utf-8').write('\n'.join(lines) + '\n'); print('%-36s %s' % (name, ' | '.join('%d characters' % len(x) for x in lines)))
