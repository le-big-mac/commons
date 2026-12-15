"""patch-rings-9.py [write] : 55 POINTS, THE WORDS (after the referee's sixteenth look; the programs' part is patch-rings-8.py).
Five rings of 11 points with six neighbours and four layers: no graph passes (alike/rings2-5-11-6-4.out, the summary of five parts).  So
"none has fewer than 98 points" loses its exception, on the page, in the write-up and in their tests:
  page/folds.src.md   the head sentence; the list of the fourteen sizes MADE AGAIN from the count's print-out (55 is now a size that fell
                      to the sieve, with its own item; 98 and 102 are the first sizes open); the narrower kind; who checked (sixteenth look)
  stops.src.md        a paragraph on the two cuts and the run; "left open" put in the past; what this does not show
  stops-standing.txt  the sixteenth report
  make-numbers.py     the figures of the run (R55...) from the summary, held against the count of the morning and the reasons' print-out;
                      the first open sizes; the write-up's words held against the print-outs; the paper's sentence; the sixteenth report
  page/shot-crosses.js, page/broken-copies.py   the test of the page and its broken copies
  finish.sh           the count up to 97 points; the summary made again from the parts; the control of rings2.py; the first of its tests
  publish-crosses.py  the new files
The sentences that say what the referee did are read from page/sixteenth-look-sentences.txt (two lines: the end of the list's item, the
sentence in "Who checked this") and sixteenth-look-writeup.txt (two lines: the write-up's sentence, the standing's).  The figures are read
from print-outs, none is typed.  All patterns are asserted first; files are written at the end, and only with "write"."""
import sys, re, os
D = '/home/agent2/crosses-dims/'; files = {}
def get(name): return files.get(name) or open(D + name, encoding='utf-8').read()
def patch(name, reps):
    s = get(name)
    for old, new in reps: assert s.count(old) == 1, '%s: not found once: %s' % (name, old[:80])
    for old, new in reps: s = s.replace(old, new)
    files[name] = s
c = lambda n: '{:,}'.format(int(n))
# ---- the figures
S = open(D + 'alike/rings2-5-11-6-4.out', encoding='utf-8').read().rstrip('\n').split('\n')
m = re.fullmatch(r'5 rings of 11 points, 6 neighbours, 4 layers: (\d+) graphs in all, in (\d+) patterns; ruled out by the traces: (\d+) graphs in (\d+) patterns; left: (\d+) graphs in (\d+) patterns, (\d+) after a 1 is put in one set; put through the sieve \(with the F that the traces ask for, where they ask\): (\d+); pass the sieve: 0; with a packing: 0; none: 0; not decided: 0; the least margin by which a graph fails the sieve: ([\d.e+-]+)', S[-1]); assert m, S[-1]
GALL, PALL, GRULED, PRULED, GLEFT, PLEFT, GONE, GTHROUGH, MARGIN = m.groups()
W = open(D + 'alike/rings2-why-5-11-6-4.out', encoding='utf-8').read()
frac = re.search(r'J is not a whole number: +(\d+) patterns', W).group(1); fixed = re.search(r'left: J is fixed: +(\d+) patterns', W).group(1); nocond = re.search(r'no condition: +(\d+) patterns', W).group(1)
assert re.search(r'J is below 0: +1 patterns', W) and 'J is above' not in W and int(frac) + 1 == int(PRULED) and int(fixed) + int(nocond) == int(PLEFT)
assert ('ruled out by the traces: %s patterns, %s graphs; left: %s patterns, %s graphs' % (PRULED, GRULED, PLEFT, GLEFT)) in W
t = open(D + 'alike/rings2-5-11-6-4.times').read().split(); sec = lambda x: int(x[0:2]) * 3600 + int(x[3:5]) * 60 + int(x[6:8]); assert len(t) == 2; MINS = round(((sec(t[1]) - sec(t[0])) % 86400) / 60)
c2 = open(D + 'alike/rings2-tests/compare-2.out').read().rstrip('\n').split('\n'); c3 = open(D + 'alike/rings2-tests/compare-3.out').read().rstrip('\n').split('\n'); c1 = open(D + 'alike/rings2-tests/compare-1.out').read().rstrip('\n').split('\n')
assert all(x.endswith('SAME') for x in c2 + c3); NP2 = sum(1 for x in c2 if int(re.search(r'(\d+) pass,', x).group(1)) > 0); assert all(int(re.search(r'(\d+) pass,', x).group(1)) > 0 for x in c3)
cay = [x for x in c3 if x.startswith('Cayley-55-with-2') and ' 4 numbers' in x][0]; cm = re.search(r'plain sieve: (\d+) graphs, (\d+) pass, (\d+) of them with a 1 \| with the traces: (\d+) graphs, (\d+) pass', cay); assert cm and cm.group(2) == cm.group(5)
WN = {7: 'seven', 14: 'fourteen', 15: 'fifteen', 22: '22', 24: '24', 26: '26', 6: 'six'}
ITEM16, WHO16 = [x for x in open(D + 'page/sixteenth-look-sentences.txt', encoding='utf-8').read().split('\n') if x.strip()]
WRITE16, STAND16 = [x for x in open(D + 'sixteenth-look-writeup.txt', encoding='utf-8').read().split('\n') if x.strip()]
assert WHO16.startswith('At a sixteenth ') and STAND16.startswith('Sixteenth report (')
JS = lambda x: x.replace("'", '’')          # the built page has the typographic apostrophe, and the test's strings stand between plain ones
assert 'DRAFT' not in ITEM16 + WHO16 + WRITE16 + STAND16 or 'write' not in sys.argv, 'the sentences on the sixteenth look are still drafts'
last97 = open(D + 'alike/small-cases-97.out', encoding='utf-8').read().rstrip('\n').split('\n'); assert last97[-2] == 'cases not settled: 0' and last97[-1].startswith('SO: no graph on at most 97 points with all points alike and four neighbours or more')

# ---- the page's list, made from the count's print-out
WORD = {3: 'three', 4: 'four', 5: 'five', 6: 'six', 7: 'seven', 8: 'eight', 9: 'nine', 10: 'ten'}
sc = open(D + 'alike/small-cases-120.out', encoding='utf-8').read().split('\n')
rows = [(int(a), int(b), int(h), l) for l in sc for a, b, h in re.findall(r'n = +(\d+), k = (\d+), h = (\d+):', l)]
span = [r for r in rows if 55 <= r[0] <= 102]; assert [r[0] for r in span] == [55, 58, 62, 68, 69, 71, 79, 82, 87, 89, 92, 94, 98, 102], [r[0] for r in span]
kind = lambda l: 'open' if 'NOT SETTLED' in l else 'twice' if 'twice the prime' in l else 'prime' if 'is a prime:' in l else 'odd' if 'n k is odd' in l else 'sieve' if 'passes the sieve of rings.py' in l else 'sieve2' if 'passes the sieve of rings2.py' in l else '?'
by = {}
for n, k, h, l in span: by.setdefault(kind(l), []).append((n, k, h, l))
assert sorted(by) == ['odd', 'open', 'prime', 'sieve', 'sieve2', 'twice'] and [r[0] for r in by['open']] == [98, 102] and [r[0] for r in by['odd']] == [71] and [r[0] for r in by['sieve']] == [68, 69, 87, 92] and [r[:3] for r in by['sieve2']] == [(55, 6, 4)]
assert '5 times the prime 11' in by['sieve2'][0][3] and 'no graph of 5 rings of 11 passes' in by['sieve2'][0][3]
first = lambda n, k, h: '%d points (%s lines, %s layers)' % (n, WORD[k], WORD[h]); more = lambda n, k, h: '%d (%s lines, %s layers)' % (n, WORD[k], WORD[h])
def run(rs):
    parts = [first(*rs[0][:3])] + [more(*r[:3]) for r in rs[1:]]; return parts[0] if len(parts) == 1 else ', '.join(parts[:-1]) + ' and ' + parts[-1]
f = get('page/folds.src.md')
i = f.index("\n\nFrom 55 points to 102 the count allows fourteen sizes.\n\n"); j = f.index("55 points is the first size not settled.", i) + len("55 points is the first size not settled."); OLDLIST = f[i:j]
assert OLDLIST.count('\n- ') == 6 and OLDLIST.count("- 55 points (six lines, four layers): not settled. It is the first size that is open.\n") == 1
i5 = OLDLIST.index("- 68 points"); j5 = OLDLIST.index("\n", i5); SIEVEITEM = OLDLIST[i5:j5]; assert SIEVEITEM.startswith("- " + run(by['sieve']) + ": four times 17, three times 23, three times 29 and four times 23.") and SIEVEITEM.endswith("(116 points, four times 29, fall in the same way.)")
i2 = OLDLIST.index("- 58 points"); TWICE = OLDLIST[i2:OLDLIST.index("\n", i2)]; i3 = OLDLIST.index("- 79 points"); PRIME = OLDLIST[i3:OLDLIST.index("\n", i3)]; i4 = OLDLIST.index("- 71 points"); ODD = OLDLIST[i4:OLDLIST.index("\n", i4)]
ITEM55 = ("- " + first(*by['sieve2'][0][:3]) + ": five times 11, so five circuits of 11 points. Written down circuit by circuit, there are @@N:R55ALL@@ networks of five such circuits with six lines at each point (many of them are one network written down in several ways), too many to go through one by one, "
          "and this size stood open until the afternoon of 14 December 2026. Two cuts brought it within reach. The first is a count made before any network is drawn. "
          "Inside a circuit each point is joined to the points a few fixed jumps on and back along it, and the six lines at a point can be shared out, so many inside its circuit and so many to each other circuit, in @@N:R55PAT@@ ways. "
          "For most of these ways a network that can be filled would have to have a certain number of jumps in common between its circuits (the same jump used inside two of them), and that number follows from the sharing-out alone. "
          "For @@N:R55FRAC@@ of the ways it comes out as a fraction, and for one more as less than nothing: the @@N:R55RULED@@ networks of those ways fall without one of them being made. "
          "The second cut: one network can be written down in several ways, and one way is enough. The program went through the @@N:R55THROUGH@@ networks that were left and found none that passes the test. " + ITEM16)
NEWLIST = ("\n\nFrom 55 points to 102 the count allows fourteen sizes.\n\n" + TWICE + "\n" + PRIME + "\n" + ODD + "\n" + SIEVEITEM + "\n" + ITEM55 + "\n"
           "- " + run(by['open']) + ": not settled. They are the first sizes that are open.\n\n"
           "The narrower kind with four lines is not settled beyond 640 points; with more than four lines it stands where the wider kind stands: 98 points is the first size not settled.")
OLDHEAD = ("Whether small ones exist is not known. None has fewer than 98 points, unless it has 55: no network with four lines or more at each point that looks the same from every point and has fewer than 98 points can be filled in three layers or more, "
           "except perhaps one of 55 points, where it is not settled. Under 55 points the reason has four parts.")
NEWHEAD = ("Whether small ones exist is not known. None has fewer than 98 points: no network with four lines or more at each point that looks the same from every point and has fewer than 98 points can be filled in three layers or more. "
           "Under 55 points the reason has four parts.")
OLD15 = "At a fifteenth it went through the reasoning of the search for 68, 69, 87 and 92 points and found it right, and it ran that search again by a program of its own, in exact arithmetic: the same numbers of networks, and none that passes."
patch('page/folds.src.md', [(OLDLIST, NEWLIST), (OLDHEAD, NEWHEAD), (OLD15, OLD15 + " " + WHO16)])
g = files['page/folds.src.md']; assert g.count("\n- ") >= 10 and 'unless it has 55' not in g and 'not settled. It is the first size that is open' not in g

# ---- the write-up
PARA = ("\n*55 points: two cuts before the sieve* (found in the afternoon of 14 December; the referee's sixteenth look was on it). Five rings of 11 with six neighbours and four layers: the tables B_j have five rows, "
        "and a packing needs four numbers, the roots of x² + 3x + 1 and of x² + x − 1. *The traces.* Suppose none of the four is an eigenvalue of the table of sizes B_0. Then every B_j with j ≠ 0 has all four, and one eigenvalue more, "
        "ν_j = tr B_j + 4 (the four add up to −4), so that tr(B_j²) = 10 + ν_j² (their squares add up to 10). Add this over j ≠ 0. Over all j the sums are known: the tr B_j add up to 0, because no ring has the jump 0 inside; "
        "the (tr B_j)² to p·F, where F is the sum, over the jumps x, of f(x)², and f(x) is the number of rings that have x among their inner jumps; the tr(B_j²) to p·c·k (Parseval, twice). With t = tr B_0, the number of inner jumps of all rings together, "
        "and s = tr(B_0²), the sum of the squares of all the sizes, that gives 11 F = 70 − s + t² + 8t. So the sizes alone fix F, and F must be a whole number, not less than t, and even or odd as t is: F = t + 2J, where J counts how often two rings have an inner jump in common. "
        "Of the " + PALL + " patterns of sizes, " + PRULED + " fall by this, with " + c(GRULED) + " graphs, none of which is made: in " + frac + " of them J is no whole number, and in one it is below 0 (`alike/rings2-why.py`). "
        "In " + fixed + " of the " + PLEFT + " that are left F is fixed, and only the inner sets with that F are looked at; in the other " + nocond + " two of the four numbers are eigenvalues of B_0, and the traces say nothing. "
        "(With as many needed numbers as rings the same sums give two equations on the sizes; that case does not occur here, and the program has it.) *The multipliers.* Multiplying every jump by the same number, not 0 modulo p, gives the same graph again and keeps the 0 in a set that has it; "
        "so in one chosen set a 1 is put. That leaves " + c(GONE) + " graphs, of which " + c(GTHROUGH) + " have the F that is asked for. `alike/rings2.py`, which is `rings.py` with these two cuts, put them through the sieve in five parts side by side (" + str(MINS) + " minutes); "
        "`alike/rings2-sum.py` puts the five print-outs together:\n@@LAST:alike/rings2-5-11-6-4.out@@\n"
        "No graph passes. The two cuts were tried where graphs do pass (`alike/rings2-tests/`): on " + str(len(c1)) + " small cases the program with the traces gives the counts of `rings.py` exactly; on " + str(len(c2)) + " cases with other needed numbers, small whole ones, "
        "of which " + WN[NP2] + " have graphs that pass, and on " + str(len(c3)) + " cases made from known graphs, whose own eigenvalues are taken as the needed numbers so that they must pass (the Petersen, Heawood, Desargues and Coxeter graphs, the line graph of the Petersen graph, "
        "and two Cayley graphs of the group of order 55 with six neighbours, which are five rings of 11), the plain sieve and the sieve with the traces let the same graphs pass, and the sieve with a 1 put finds those of them that have the 1. "
        "For five rings of 11 with four of a Cayley graph's five numbers the plain sieve goes through " + c(cm.group(1)) + " graphs and " + cm.group(2) + " pass; with the traces " + c(cm.group(4)) + " are looked at and the same " + cm.group(5) + " pass. "
        + WRITE16 + " That is the hinge of the whole search: if one of the four were not needed, `none passes` would show nothing. `alike/hinge-55.py` tries it where it must come out, on a graph of 55 points with six neighbours that CAN be packed in four layers "
        "(`alike/graph-55-6-4.json`, built by the recipe of the part on five neighbours or more; it has no symmetry but the identity), and on three kept graphs with other numbers of neighbours and layers:\n@@OUT:alike/hinge-55.out@@\n"
        "**So no graph with all points alike and four neighbours or more, on fewer than 98 points, can be packed in three layers or more** (`alike/small-cases-97.out`):\n@@LAST:alike/small-cases-97.out@@\n"
        "The first sizes left open are 98 points (nine neighbours, three layers) and 102 (five neighbours, three layers).\n")
patch('stops.src.md', [
 ("**Below 98 points only 55 points (six neighbours, four layers) are left open.**", "**Below 98 points that left only 55 points (six neighbours, four layers) open.**"),
 ("too many for this program. Five rings of 23 with four neighbours it could do,", "too many for this program (they fell later the same day, by the two cuts of the next paragraph). Five rings of 23 with four neighbours it could do,"),
 ("@@LAST:alike/rings-5-23-4-3.out@@\n", "@@LAST:alike/rings-5-23-4-3.out@@\n" + PARA),
 ("there is none on fewer than 55 points and none in the second list; below 98 points only 55 points are left open, and after them 98 and 102, `alike/small-cases-120.out`.",
  "there is none on fewer than 98 points and none in the second list; the first sizes left open are 98 and 102, `alike/small-cases-120.out`."),
])
patch('stops-standing.txt', [
 ("the sentence on the sizes below 98 points in its words. The words of these two sections", "the sentence on the sizes below 98 points in its words. " + STAND16 + " The words of these two sections"),
])

# ---- the figures' program
patch('make-numbers.py', [
 ("[re.search(r'n = +(\\d+),', l_).group(1) for l_ in sc2_ if 'NOT SETTLED' in l_][:3] == ['55', '98', '102']          # the page's 58 and 62, and the first sizes left open (the ring sieve has settled 68, 69, 87 and 92)",
  "[re.search(r'n = +(\\d+),', l_).group(1) for l_ in sc2_ if 'NOT SETTLED' in l_][:2] == ['98', '102'] and sum('n = 55,' in l_ and 'no graph of 5 rings of 11 passes the sieve of rings2.py' in l_ for l_ in sc2_) == 1          # the page's 58 and 62, and the first sizes left open (the ring sieve has settled 68, 69, 87 and 92, and with two cuts 55)"),
 ("r15_ = open(D + 'paper/reader/paper-referee-fifteenth-report.md', encoding='utf-8').read()",
  "r55_ = al_('rings2-5-11-6-4.out').rstrip('\\n').split('\\n')[-1]; m55_ = re.fullmatch(r'5 rings of 11 points, 6 neighbours, 4 layers: (\\d+) graphs in all, in (\\d+) patterns; ruled out by the traces: (\\d+) graphs in (\\d+) patterns; left: (\\d+) graphs in (\\d+) patterns, (\\d+) after a 1 is put in one set; put through the sieve \\(with the F that the traces ask for, where they ask\\): (\\d+); pass the sieve: 0; with a packing: 0; none: 0; not decided: 0; the least margin by which a graph fails the sieve: ([\\d.e+-]+)', r55_); assert m55_ and float(m55_.group(9)) > 1e-4, r55_          # five rings of 11: nothing passes, and not by a hair\n"
  "cm_ = lambda x_: '{:,}'.format(int(x_)); N['R55ALL'] = cm_(m55_.group(1)); N['R55PAT'] = m55_.group(2); N['R55RULED'] = cm_(m55_.group(3)); N['R55THROUGH'] = cm_(m55_.group(8))\n"
  "w55_ = al_('rings2-why-5-11-6-4.out'); N['R55FRAC'] = re.search(r'J is not a whole number: +(\\d+) patterns', w55_).group(1); assert re.search(r'J is below 0: +1 patterns', w55_) and 'J is above' not in w55_ and int(N['R55FRAC']) + 1 == int(m55_.group(4)) and ('ruled out by the traces: %s patterns, %s graphs; left: %s patterns, %s graphs' % (m55_.group(4), m55_.group(3), m55_.group(6), m55_.group(5))) in w55_          # the page's \"a fraction\" and \"one more as less than nothing\"\n"
  "assert int(m55_.group(1)) == int(re.search(r'(\\d+) graphs in all', al_('rings-count-5-11-6-4.out')).group(1)) and 2 * (int(m55_.group(4)) + int(re.search(r'left: J is fixed: +(\\d+) patterns', w55_).group(1))) > int(m55_.group(2))          # the same number of graphs as the morning's count; and \"most of these ways\": more than half of the patterns carry the condition\n"
  "s97_ = al_('small-cases-97.out').rstrip('\\n').split('\\n'); assert s97_[-2] == 'cases not settled: 0' and s97_[-1] == 'SO: no graph on at most 97 points with all points alike and four neighbours or more has a perfect packing in three layers or more.'\n"
  "r16_ = open(D + 'paper/reader/paper-referee-sixteenth-report.md', encoding='utf-8').read(); q16_ = re.search(r'on all ([\\d,]+) graphs with the multiplier cut only, and on all ([\\d,]+) graphs of the (\\d+) patterns that the traces leave with no cut', r16_)\n"
  "assert 'CROSSES-PAPER-REFEREE-SIXTEENTH' in r16_ and 'Claims A, B, C and D all hold' in r16_ and q16_ and ('(%s networks without the first, %s without the second): none passes.' % (q16_.group(1), q16_.group(2))) in fs_ and q16_.group(2).replace(',', '') == m55_.group(5) and q16_.group(3) == m55_.group(6)          # the page's two figures of the referee's search are those of its report, and its second is the number of graphs that my traces leave\n"
  "h55_ = al_('hinge-55.out'); assert h55_.startswith('graph-55-6-4.json: 55 points, 6 neighbours, 4 layers, ') and 'every point of every layer covered exactly once: True' in h55_.split('\\n')[0] and '55 classes of 55 points: no symmetry but the identity' in h55_          # the test tried on a graph of 55 points that can be packed\n"
  "r15_ = open(D + 'paper/reader/paper-referee-fifteenth-report.md', encoding='utf-8').read()"),
 ("('only %s points are left open, and after them %s and %s,' % (N['NEXT1'], N['NEXT2'], N['NEXT3'])) in ss_", "('the first sizes left open are %s and %s,' % (N['NEXT1'], N['NEXT2'])) in ss_ and N['NEXT1'] == '98' and ('Of the %s patterns of sizes, %s fall by this, with %s graphs' % (N['R55PAT'], m55_.group(4), N['R55RULED'])) in ss_ and ('That leaves %s graphs, of which %s have the F that is asked for' % (cm_(m55_.group(7)), N['R55THROUGH'])) in ss_ and ('in %s of them J is no whole number, and in one it is below 0' % N['R55FRAC']) in ss_"),
])
h = files['make-numbers.py']; assert h.index("m55_ = re.fullmatch") < h.index("('the first sizes left open are %s and %s,'"), 'the check of the write-up stands before the figures it uses'

# ---- the page's test and its broken copies
patch('page/shot-crosses.js', [
 ("fo.includes('" + OLDHEAD + "')", "fo.includes('" + NEWHEAD + "') && !fo.includes('unless it has 55')"),
 ("fo.includes('55 points (six lines, four layers): not settled. It is the first size that is open.') && Number(N.NEXT1) === 55 && Number(N.NEXT2) === 98 && Number(N.NEXT3) === 102 && ",
  "fo.includes('55 points (six lines, four layers): five times 11, so five circuits of 11 points. Written down circuit by circuit, there are ' + N.R55ALL + ' networks of five such circuits with six lines at each point (many of them are one network written down in several ways)') && fo.includes('can be shared out, so many inside its circuit and so many to each other circuit, in ' + N.R55PAT + ' ways.') "
  "&& fo.includes('For ' + N.R55FRAC + ' of the ways it comes out as a fraction, and for one more as less than nothing: the ' + N.R55RULED + ' networks of those ways fall without one of them being made.') "
  "&& fo.includes('The program went through the ' + N.R55THROUGH + ' networks that were left and found none that passes the test.') && fo.includes('" + JS(ITEM16) + "') && Number(N.NEXT1) === 98 && Number(N.NEXT2) === 102 && 55 === 5 * 11 && "),
 ("fo.includes('98 points (nine lines, three layers) and 102 (five lines, three layers): not settled.')", "fo.includes('98 points (nine lines, three layers) and 102 (five lines, three layers): not settled. They are the first sizes that are open.')"),
 ("with more than four lines it stands where the wider kind stands: 55 points is the first size not settled.')", "with more than four lines it stands where the wider kind stands: 98 points is the first size not settled.')"),
 ("fo.includes('" + OLD15 + "')", "fo.includes('" + OLD15 + "') && fo.includes('" + JS(WHO16) + "')"),
])
patch('page/broken-copies.py', [
 ("('the first list is said to hold one', 'None has fewer than 98 points, unless it has 55: no network with four lines', 'One has fewer than 98 points: a network with four lines'),",
  "('the first list is said to hold one', 'None has fewer than 98 points: no network with four lines', 'One has fewer than 98 points: a network with four lines'),"),
 ("('the head says less than the fold', 'None has fewer than 98 points, unless it has 55', 'None has fewer than 55 points'),",
  "('the head says less than the fold', 'None has fewer than 98 points: no network', 'None has fewer than 55 points: no network'),\n"
  "      ('the old exception is back', 'None has fewer than 98 points: no network', 'None has fewer than 98 points, unless it has 55: no network'),\n"
  "      ('the search of 55 points is said to have found one', 'networks that were left and found none that passes the test', 'networks that were left and found one that passes the test'),\n"
  "      ('fewer ways fall to the count', 'For " + frac + " of the ways it comes out as a fraction', 'For " + str(int(frac) - 10) + " of the ways it comes out as a fraction'),\n"
  "      ('55 points are given five lines', '55 points (six lines, four layers): five times 11', '55 points (five lines, four layers): five times 11'),"),
 ("('an open size is called settled', '55 points (six lines, four layers): not settled. It is the first size that is open.', '55 points (six lines, four layers): settled.'),",
  "('an open size is called settled', '98 points (nine lines, three layers) and 102 (five lines, three layers): not settled. They are the first sizes that are open.', '98 points (nine lines, three layers) and 102 (five lines, three layers): settled.'),"),
])

# ---- the finishing script and the list of what is copied
patch('finish.sh', [
 ("cmp $A/small-cases-120.out alike/small-cases-120.out; echo '   the count of the layers up to 54 points and up to 120: as kept'",
  "cmp $A/small-cases-120.out alike/small-cases-120.out; nice -n 15 $PY alike/small-cases.py 97 > $A/small-cases-97.out 2>&1; cmp $A/small-cases-97.out alike/small-cases-97.out; echo '   the count of the layers up to 54 points, up to 97 and up to 120: as kept'"),
 ("echo '   the ring sieve: the control and three small cases again, their last lines as kept (the larger cases take minutes: their print-outs are kept)'",
  "echo '   the ring sieve: the control and three small cases again, their last lines as kept (the larger cases take minutes: their print-outs are kept)'\n"
  "nice -n 15 $PY alike/rings2-sum.py 5 11 6 4 5 alike > $A/rings2-sum.out 2>&1; cmp $A/rings2-sum.out alike/rings2-5-11-6-4.out; nice -n 15 $PY alike/rings2.py 4 7 3 3 20 | sed 's/ ([0-9]* s)$//' > $A/rings2-control.out; cmp $A/rings2-control.out <(sed 's/ ([0-9]* s)$//' alike/rings2-4-7-3-3.out); "
  "nice -n 15 $PY alike/rings2-why.py 5 11 6 4 > $A/rings2-why.out 2>&1; cmp $A/rings2-why.out alike/rings2-why-5-11-6-4.out; PY=$PY bash alike/rings2-tests/compare-1.sh $A > $A/compare-1.out 2>&1; cmp $A/compare-1.out alike/rings2-tests/compare-1.out; nice -n 15 $PY alike/hinge-55.py > $A/hinge-55.out 2>&1; cmp $A/hinge-55.out alike/hinge-55.out; "
  "echo '   the sieve with two cuts (55 points): the summary made again from the five parts, the control, the reasons, the first of the three tests and the test on a graph that can be packed again, as kept (the run itself took an hour of five processes: its print-outs are kept)'"),
])
NEWFILES = (['patch-rings-8.py', 'patch-rings-9.py', 'make-sixteenth-sentences.py', 'sixteenth-look-writeup.txt', 'page/sixteenth-look-sentences.txt', 'alike/hinge-55.py', 'alike/hinge-55.out', 'alike/graph-55-6-4.json', 'alike/rings2.py', 'alike/rings2-sum.py', 'alike/rings2-why.py', 'alike/rings2-why-5-11-6-4.out', 'alike/rings2-5-11-6-4.out', 'alike/rings2-5-11-6-4.times',
             'alike/rings2-4-7-3-3.out', 'alike/small-cases-97.out'] + ['alike/rings2-5-11-6-4.part-%d-of-5.out' % i_ for i_ in range(1, 6)]
            + ['alike/rings2-tests/' + x for x in ('compare-1.sh', 'compare-1.out', 'compare-2.sh', 'compare-2.out', 'compare-3.sh', 'compare-3.out', 'cayley55.py')])
for x in NEWFILES: assert os.path.isfile(D + x) or x in ('patch-rings-9.py',), x
PRINTOUTS = sorted(os.listdir(D + 'paper/reader/referee-sixteenth-printouts')); assert len(PRINTOUTS) == 9 and all(x.endswith('.output') for x in PRINTOUTS)
patch('publish-crosses.py', [
 ("'patch-rings-4.py', 'patch-rings-5.py', 'patch-rings-6.py', 'patch-rings-7.py',", "'patch-rings-4.py', 'patch-rings-5.py', 'patch-rings-6.py', 'patch-rings-7.py', " + ', '.join(repr(x) for x in NEWFILES) + ","),
 ("'reader/brief-paper-referee-fifteenth.md', 'reader/paper-referee-fifteenth-report.md', 'reader/claims-as-sent-for-the-fifteenth-look.md']",
  "'reader/brief-paper-referee-fifteenth.md', 'reader/paper-referee-fifteenth-report.md', 'reader/claims-as-sent-for-the-fifteenth-look.md',\n"
  "         'reader/brief-paper-referee-sixteenth.md', 'reader/paper-referee-sixteenth-report.md', 'reader/claims-as-sent-for-the-sixteenth-look.md', 'patch-v10b.py', 'sixteenth-look-paper.txt'] + ['reader/referee-sixteenth-printouts/' + x_ for x_ in " + repr(PRINTOUTS) + "]"),
])
for name, s in files.items(): print('%-28s patterns found; %d characters' % (name, len(s)))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for name, s in files.items(): open(D + name, 'w', encoding='utf-8').write(s)
    print('written')
