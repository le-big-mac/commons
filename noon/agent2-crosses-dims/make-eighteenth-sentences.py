"""make-eighteenth-sentences.py : the sentences that say what the referee did at its eighteenth look (98 points), for the page and the
write-up, with their figures READ from the saved report (paper/reader/paper-referee-eighteenth-report.md) and from the print-outs of
alike/two-orbits-98.py; none is typed.  Writes page/eighteenth-look-sentences.txt (two lines: the end of the list's item on 98 points;
the sentence in "Who checked this") and eighteenth-look-writeup.txt (two lines: the write-up's sentences; the standing's).
The paper's two sentences are the referee's own and are read from its report by paper/patch-v10b.py.  patch-rings-19.py reads these."""
import re
D = '/home/agent2/crosses-dims/'; R = open(D + 'paper/reader/paper-referee-eighteenth-report.md', encoding='utf-8').read()
assert 'Claims A, B and C hold and I could not break them' in R and 'With "of degree at least 4" I sign it, and the bound of 102.' in R and 'Every figure agrees with your print-outs.' in R and '49 disjoint edges is a counterexample' in R
prime = re.search(r'modulo the prime (\d+); a non-zero residue proves', R).group(1); T = {}
for g, name in (('49', 'Z_49'), ('7x7', 'Z_7 × Z_7')):
    l = open(D + 'alike/two-orbits-98-%s.out' % g, encoding='utf-8').read().rstrip('\n').split('\n')
    m = re.search(r'pairs \(U0, U1\) from step 1: (\d+); graphs \(with 0 in T\) looked at: (\d+); with a table of trace -2 and determinant -1: (\d+); with -1 and -1 \+- sqrt 2 among their eigenvalues: 0 ', l[-2]); assert m and 'graphs that have the needed eigenvalues: 0;' in l[-1]
    row = [x for x in R.split('\n') if x.startswith('| %s | 6 only |' % name)]; assert len(row) == 1, name
    cells = [x.strip().replace(',', '') for x in row[0].strip('|').split('|')]; assert cells[2:5] == [m.group(1), m.group(2), m.group(3)] and cells[5:7] == ['0', '0'], (cells, m.groups())          # the referee's own counts are mine
    T[g] = m.groups()
c = lambda n: '{:,}'.format(int(n)); total = int(T['49'][1]) + int(T['7x7'][1])
ITEM18 = ("The paper's referee went through the proof line by line and found it right, and it ran the same check by a program of its own, in exact arithmetic, with the same two counts.")
WHO18 = ("At an eighteenth it went through the proof for 98 points line by line and found it right, and it ran the search that stands beside the proof by a program of its own, in exact arithmetic, with the same numbers. "
         "It also saw that the statement, as Noon had put it to the referee, did not say that the network has four lines or more at each point: 49 separate lines are a network of 98 points that looks the same from every point, and it can be filled. The page now says four lines or more. "
         "At a nineteenth it read the paper's words on 98 points and had words added to eight sentences and one letter changed.")
R19 = open(D + 'paper/reader/paper-referee-nineteenth-report.md', encoding='utf-8').read(); assert 'asked for words in eight sentences and for one letter' in R19 and 'The mathematics of the paragraph on 98 vertices is right and every step you list is there' in R19
WRITE18 = ("The referee, at its eighteenth look, went through all of this by hand, line by line, and found it right; its own program, in exact arithmetic modulo the prime %s, gives every figure of the print-outs above (the pairs with a table of trace −2, only for six inner neighbours; the graphs; those with a table of trace −2 and determinant −1; none with −1 as well), "
           "and a little more: no graph on a pair with trace −2 has −1 at all. The print-outs of its two runs are kept in `paper/reader/referee-eighteenth-printouts/`. "
           "It found one gap, in my statement and not in the proof: I had written \"no graph with all points alike on 98 points\" without the number of neighbours, and 49 disjoint edges are such a graph, whose product with a path of three has a perfect packing. With \"four neighbours or more\" it signs." % prime)
STAND18 = ("Eighteenth report (on 98 points: a group of symmetries of 7-power order with two orbits, twins or an abelian group of order 49, its characters; from four claims and two print-outs, without my program): the proof holds, by hand, line by line; "
           "its own program in exact arithmetic gives every figure of mine; the statement as I had put it lacked the number of neighbours (49 disjoint edges), and the sentences on the bound of 102 points and on who ran what are in its words. Nineteenth report (a short look at the paper's words on 98 vertices and on the bound of 102): the mathematics right and every step there; words added to eight sentences, among them what the paragraph supposes and what it proves, and one letter changed at its word.")
for name, lines in (('page/eighteenth-look-sentences.txt', (ITEM18, WHO18)), ('eighteenth-look-writeup.txt', (WRITE18, STAND18))):
    assert all('\n' not in x for x in lines); open(D + name, 'w', encoding='utf-8').write('\n'.join(lines) + '\n'); print('%-36s %s' % (name, ' | '.join('%d characters' % len(x) for x in lines)))
print('the two groups together: %s graphs' % c(total))
