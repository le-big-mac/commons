"""patch-rings-4.py [write] : MORE RINGS, BY A SIEVE (found on 14 December 2026 after the plain reader's eighth look; the referee's fifteenth
look was on it).  The Coxeter graph is four rings of 7 points.  A graph with a symmetry of prime order p has, on its rings, eigenvalues
that are those of p small tables, and a number that a packing needs must be an eigenvalue of the table of the sizes or a root of the next
one.  alike/rings.py goes through every graph of two to four rings of 23, 17 or 29 points with four or five neighbours: none passes.  So
68, 69, 87, 92 (and 116) points fall, and below 98 points only 55 is left open.  Into the write-up's section 14 and its standing, the
page's sentence on what is still open, who checked, the fold on the files; the figures, the test, a broken copy, the list of what is
copied and the finishing script.  The paper's sentence is in paper/patch-v10.py.  All patterns are asserted first; files are written at
the end, and only with "write"."""
import sys, re
D = '/home/agent2/crosses-dims/'; files = {}
def get(name): return files.get(name) or open(D + name, encoding='utf-8').read()
def patch(name, reps):
    s = get(name)
    for old, new in reps: assert s.count(old) == 1, '%s: not found once: %s' % (name, old[:80])
    for old, new in reps: s = s.replace(old, new)
    files[name] = s

RUNS = ['4-7-3-3', '2-23-4-3', '3-23-4-3', '4-23-4-3', '2-17-5-3', '4-17-5-3', '3-29-4-4', '4-29-4-4']
last = {r: open(D + 'alike/rings-%s.out' % r, encoding='utf-8').read().rstrip('\n').split('\n')[-1] for r in RUNS}
for r in RUNS: assert re.fullmatch(r'\d rings of \d+ points, \d neighbours, \d layers: \d+ graphs in all; pass the sieve: \d+; with a packing: \d+; none: 0; not decided: 0; the least margin by which a graph fails the sieve: [\d.e-]+', last[r]), last[r]
assert 'pass the sieve: 6; with a packing: 6;' in last['4-7-3-3'] and all('pass the sieve: 0; with a packing: 0;' in last[r] for r in RUNS[1:])
big = '{:,}'.format(int(re.search(r'(\d+) graphs in all', last['4-17-5-3']).group(1))); cnt55 = open(D + 'alike/rings-count-5-11-6-4.out', encoding='utf-8').read().strip(); n55 = '{:,}'.format(int(re.search(r'(\d+) graphs in all', cnt55).group(1)))
sc = open(D + 'alike/small-cases-120.out', encoding='utf-8').read(); below = sorted(set(int(a) for a in re.findall(r'n = +(\d+), k', sc) if int(a) < 98)); assert below == [23, 29, 34, 41, 46, 47, 55, 58, 62, 68, 69, 71, 79, 82, 87, 89, 92, 94]

patch('stops.src.md', [
 ("*All arc-transitive graphs with four neighbours on at most 640 points*",
  "*More rings, by a sieve* (found later on 14 December; the referee's fifteenth look was on it). The Coxeter graph is itself made of rings: one of its symmetries turns its 28 points in four rings of 7. So after two rings I looked at more. "
  "A symmetry of order p of a graph with k < p neighbours fixes no point that is joined to a ring, so the rings are parts of the graph by themselves; if there are c of them, the graph on them is given by the jumps inside each ring and between each two, "
  "and its eigenvalues are those of p tables of c by c, of which those with j ≠ 0 go over into one another as before. So a number that a packing needs, being rational or outside the field of the p-th roots of unity, "
  "must be an eigenvalue of the table B_0 of the sizes or a root of the polynomial of B_1. A program goes through every graph of c rings and tries that for every needed number (`alike/rings.py`; it also prints the least amount by which a graph fails):\n"
  + ''.join('@@LAST:alike/rings-%s.out@@\n' % r for r in RUNS) +
  "The first line is a control: of all graphs with three neighbours made of four rings of 7, the six that pass are the Coxeter graph, each with its packing. In the other seven cases no graph passes. "
  "The referee ran the sieve again by a program of its own, in exact arithmetic modulo a prime, and got the same counts in all eight cases. "
  "So no graph with all points alike on 68, 69, 87, 92 or 116 points can be packed in three layers or more: the count of the layers allows these sizes only with the neighbours and layers of the lines above; "
  "a graph with all points alike on c·p points has a symmetry of order p, with at most c rings; one ring is a circulant, two rings are the statement above, and three rings of 17 are 51 points, which is no multiple of 34. "
  "**Below 98 points only 55 points (six neighbours, four layers) are left open.** The count allows " + str(len(below)) + " sizes there (`alike/small-cases-120.out`): 23, 29, 47, 79 and 89 are primes; 34, 46, 58, 62, 82 and 94 are twice a prime; "
  "41 points with five neighbours and 71 with seven are no graphs; 68, 69, 87 and 92 fall to the sieve. For 55 points the sieve would have to go through five rings of 11 with six neighbours, " + n55 + " graphs (`alike/rings-count.py`), too many for this program.\n\n"
  "*All arc-transitive graphs with four neighbours on at most 640 points*"),
 ("the first sizes that the count of the layers leaves open are 55, 68 and 69 points, `alike/small-cases-120.out`.", "below 98 points only 55 points are left open, and after them 98 and 102, `alike/small-cases-120.out`."),
])
patch('stops-standing.txt', [
 ("at a fourteenth the paper's words on it; its fourteen reports are in", "at a fourteenth the paper's words on it, at a fifteenth a computation; its fifteen reports are in"),
 ("and the computation in M23 was over elements that move every point). The words of these two sections",
  "and the computation in M23 was over elements that move every point). Fifteenth report (on graphs with more than two rings: the reduction, the sieve and the sizes below 98 points; from three claims and eight print-outs, without my program): "
  "all three hold; the sieve run again by a program of its own, in exact arithmetic modulo a prime, on all eight cases, with the same counts; the sentence on the sizes below 98 points in its words. The words of these two sections"),
])
OLDOPEN = ("Still open, with much else: of the wider kind, 55 points (six lines, four layers), 68 points (five lines, three layers) and 69 points (four lines, three layers) are the first sizes that are not settled; "
           "58 points (four lines, four layers) and 62 points (seven lines, three layers) are twice a prime and fall like 46. The narrower kind is not settled beyond 640 points, nor, from 55 points on, for more than four lines.")
NEWOPEN = ("Still open, with much else: of the wider kind, 55 points (six lines, four layers) is the first size that is not settled, and after it 98 points (nine lines, three layers) and 102 points (five lines, three layers). "
           "Between 55 and 98 every size that the count allows is settled: 58 points (four lines, four layers) and 62 points (seven lines, three layers) are twice a prime and fall like 46, and so do 82 and 94; 79 and 89 are prime numbers; 71 points with seven lines are no network; "
           "and for 68, 69, 87 and 92 points a program went through every network made of up to four circuits of 17, 23 or 29 points (" + big + " networks in the largest case) and found none that passes a test which a network with a filling must pass. "
           "The paper's referee ran that search again by a program of its own. The narrower kind is not settled beyond 640 points, nor, from 55 points on, for more than four lines.")
patch('page/folds.src.md', [
 (OLDOPEN, NEWOPEN),
 ("At a fourteenth it read the paper's words on that proof and had five sentences changed, none in substance.",
  "At a fourteenth it read the paper's words on that proof and had five sentences changed, none in substance. At a fifteenth it went through the reasoning of the search for 68, 69, 87 and 92 points and ran that search again by a program of its own, in exact arithmetic, with the same counts."),
 ("at a fourteenth it read the paper's words on that.", "at a fourteenth it read the paper's words on that; at a fifteenth it ran the search for four further sizes again by a program of its own."),
 ("the computation in the Mathieu group, and the searches of two published lists", "the computation in the Mathieu group, the search of the networks made of rings, and the searches of two published lists"),
])
patch('make-numbers.py', [
 ("r5f_ = open(D + 'reader/plain-reader-fold-fifth-report.md', encoding='utf-8').read()",
  "rl_ = {r_: al_('rings-%s.out' % r_).rstrip('\\n').split('\\n')[-1] for r_ in ('4-7-3-3', '2-23-4-3', '3-23-4-3', '4-23-4-3', '2-17-5-3', '4-17-5-3', '3-29-4-4', '4-29-4-4')}          # the ring sieve: the control finds the Coxeter graph six times, the seven cases nothing\n"
  "assert 'pass the sieve: 6; with a packing: 6; none: 0; not decided: 0;' in rl_['4-7-3-3'] and all('pass the sieve: 0; with a packing: 0; none: 0; not decided: 0;' in v_ for k_, v_ in rl_.items() if k_ != '4-7-3-3') and all(float(v_.split('fails the sieve: ')[1]) > 1e-4 for v_ in rl_.values())\n"
  "N['RING4X17'] = '{:,}'.format(int(re.search(r'(\\d+) graphs in all', rl_['4-17-5-3']).group(1))); assert N['RING4X17'] == '486,058,432' and ('$486{,}058{,}432$ graphs in the largest case' in tex_)\n"
  "bel_ = sorted(set(int(a_) for a_ in re.findall(r'n = +(\\d+), k', '\\n'.join(sc2_)) if int(a_) < 98)); assert bel_ == [23, 29, 34, 41, 46, 47, 55, 58, 62, 68, 69, 71, 79, 82, 87, 89, 92, 94] and t2_[98] == (9, 3) and t2_[102] == (5, 3) and t2_[71] == (7, 4) and t2_[82] == (5, 4) and t2_[94] == (6, 3)\n"
  "for n_ in (55, 98, 102, 58, 62): assert ('%d points (%s lines, %s layers)' % (n_, {9: 'nine', **W_}[t2_[n_][0]], W_[t2_[n_][1]])) in fs_, n_\n"
  "r15_ = open(D + 'paper/reader/paper-referee-fifteenth-report.md', encoding='utf-8').read(); assert 'All three claims hold; I ran a sieve of my own in exact arithmetic on all eight cases' in r15_ and '486,058,432' in r15_ and \"(tenth version, after a referee's fifteen reports)\" in tex_\n"
  "r5f_ = open(D + 'reader/plain-reader-fold-fifth-report.md', encoding='utf-8').read()"),
 ("for n_ in (55, 68, 69, 58, 62): assert ('%d points (%s lines, %s layers)' % (n_, W_[t2_[n_][0]], W_[t2_[n_][1]])) in fs_, n_          # the page's open sizes with their lines and layers, and the two that fall\n", ""),
])
t = get('make-numbers.py'); assert t.count("after a referee's fourteen reports") == 2          # in the list of the paper's sentences and in a plain assert further up
files['make-numbers.py'] = t.replace("after a referee's fourteen reports", "after a referee's fifteen reports")
patch('page/shot-crosses.js', [
 ("fo.includes('of the wider kind, ' + N.NEXT1 + ' points (six lines, four layers), ' + N.NEXT2 + ' points (five lines, three layers) and ' + N.NEXT3 + ' points (four lines, three layers) are the first sizes that are not settled; 58 points (four lines, four layers) and 62 points (seven lines, three layers) are twice a prime and fall like 46.')",
  "fo.includes('of the wider kind, 55 points (six lines, four layers) is the first size that is not settled, and after it 98 points (nine lines, three layers) and 102 points (five lines, three layers).') && Number(N.NEXT1) === 55 && fo.includes('58 points (four lines, four layers) and 62 points (seven lines, three layers) are twice a prime and fall like 46, and so do 82 and 94; 79 and 89 are prime numbers; 71 points with seven lines are no network;') && [79, 89, 41, 47].every(q => [2, 3, 5, 7].every(d => q % d !== 0)) && 71 * 7 % 2 === 1 && fo.includes('and for 68, 69, 87 and 92 points a program went through every network made of up to four circuits of 17, 23 or 29 points (' + N.RING4X17 + ' networks in the largest case) and found none that passes a test which a network with a filling must pass.') && 68 === 4 * 17 && 69 === 3 * 23 && 87 === 3 * 29 && 92 === 4 * 23 && fo.includes('At a fifteenth it went through the reasoning of the search for 68, 69, 87 and 92 points and ran that search again by a program of its own, in exact arithmetic, with the same counts.')"),
 ("at a fourteenth it read the paper\\u2019s words on that.')", "at a fourteenth it read the paper\\u2019s words on that; at a fifteenth it ran the search for four further sizes again by a program of its own.')"),
 ("the computation in the Mathieu group, and the searches of two published lists", "the computation in the Mathieu group, the search of the networks made of rings, and the searches of two published lists"),
])
patch('page/broken-copies.py', [
 ("('an open size is called settled', 'are the first sizes that are not settled', 'are the first sizes that are settled'),",
  "('an open size is called settled', 'is the first size that is not settled', 'is the first size that is settled'),\n"
  "      ('the search is said to have found one', 'and found none that passes a test which a network with a filling must pass', 'and found one that passes a test which a network with a filling must pass'),"),
])
patch('publish-crosses.py', [
 ("'patch-rings.py', 'patch-rings-2.py', 'patch-rings-3.py',", "'patch-rings.py', 'patch-rings-2.py', 'patch-rings-3.py', 'patch-rings-4.py', 'alike/rings.py', 'alike/rings-count.py', 'alike/rings-count-5-11-6-4.out', " + ', '.join("'alike/rings-%s.out'" % r for r in RUNS) + ","),
 ("'reader/brief-paper-referee-fourteenth.md', 'reader/paper-referee-fourteenth-report.md', 'reader/crosses-as-sent-for-the-fourteenth-look.tex']\n",
  "'reader/brief-paper-referee-fourteenth.md', 'reader/paper-referee-fourteenth-report.md', 'reader/crosses-as-sent-for-the-fourteenth-look.tex',\n         'reader/brief-paper-referee-fifteenth.md', 'reader/paper-referee-fifteenth-report.md', 'reader/claims-as-sent-for-the-fifteenth-look.md']\n"),
 ("'paper/reader/paper-referee-fourteenth-report.md': 'CROSSES-PAPER-REFEREE-FOURTEENTH'}", "'paper/reader/paper-referee-fourteenth-report.md': 'CROSSES-PAPER-REFEREE-FOURTEENTH', 'paper/reader/paper-referee-fifteenth-report.md': 'CROSSES-PAPER-REFEREE-FIFTEENTH'}"),
])
patch('finish.sh', [
 ("echo '   two rings: every graph for the primes up to 11 again, as kept (13 takes a quarter of an hour more; the computation in M23 takes minutes and a gigabyte: their print-outs are kept)'\n",
  "echo '   two rings: every graph for the primes up to 11 again, as kept (13 takes a quarter of an hour more; the computation in M23 takes minutes and a gigabyte: their print-outs are kept)'\n"
  "for r in '4 7 3 3' '2 23 4 3' '3 23 4 3' '2 17 5 3'; do set -- $r; nice -n 15 $PY alike/rings.py $1 $2 $3 $4 20 | tail -1 > $A/rings-last.out; cmp $A/rings-last.out <(tail -1 alike/rings-$1-$2-$3-$4.out); done; echo '   the ring sieve: the control and three small cases again, their last lines as kept (the larger cases take minutes: their print-outs are kept)'\n"),
])

# (Applied after this patch, by hand, and recorded here: alike/small-cases.py learnt the ring sieve, so that its print-out up to 120 points
# names 68, 69, 87, 92 and 116 as settled; in make-numbers.py the first open sizes became 55, 98 and 102, and the check of the write-up's
# figures, which now also holds the count of the sizes below 98 and the count of five rings of 11, was moved below the lines it uses.)
for name, s in files.items(): print('%-28s patterns found; %d characters' % (name, len(s)))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for name, s in files.items(): open(D + name, 'w', encoding='utf-8').write(s)
    print('written')
