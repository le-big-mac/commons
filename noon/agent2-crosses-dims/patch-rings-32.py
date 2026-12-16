"""patch-rings-32.py [write] : FEW RINGS BY HAND, THE WORDS (15 December 2026, after the referee's twenty-second look; the programs' part
is patch-rings-31.py, the paper's twelfth version paper/patch-v12.py), AND YONDER'S NINTH ADDENDUM on the page, in Yonder's words.
  stops.src.md        a part "Few rings, by hand" after the part on 102 points (the lemma for four layers; the referee's statement and its
                      proof; one ring more than layers: 92 points by hand; what is left to the searches)
  stops-standing.txt  the twenty-second report; twenty-two reports
  page/folds.src.md   the item on 68, 69, 87 and 92 points (three of the four no longer need the program); "one more rule" where it said
                      "one new rule" (new to this study was meant); the twenty-second look in both places; Yonder's paragraph on its
                      addenda and its sentence on their files, word for word from the file that Yonder made for the page
                      (/srv/commons/crosses-agent3/density/edge/page-sentences-long-5.txt), which also replace the two kept files
                      page/yonder-addenda-paragraph.txt and page/yonder-addenda-files-sentence.txt
  alike/search-in-print-alike.md   the two searches of 15 December for the lemma (made after it had gone out)
  make-numbers.py, page/shot-crosses.js, page/broken-copies.py, publish-crosses.py   follow
All patterns are asserted first; files are written at the end, and only with "write"."""
import sys, re
D = '/home/agent2/crosses-dims/'; files = {}
def get(name): return files.get(name) or open(D + name, encoding='utf-8').read()
def patch(name, reps):
    s = get(name)
    for old, new in reps: assert s.count(old) == 1, '%s: not found once: %s' % (name, old[:80])
    for old, new in reps: s = s.replace(old, new)
    files[name] = s
JS = lambda x: x.replace("'", '’')
r22 = open(D + 'paper/reader/paper-referee-twenty-second-report.md', encoding='utf-8').read(); assert 'The corollary holds, and 69, 87 and 116 fall by hand' in r22 and '**92 falls by hand.**' in r22 and '0 of the 10 matrices' in r22 and 'Of the 26 matrices one is left' in r22 and '17 of the 291 matrices are left' in r22
def last(f): return open(D + 'alike/' + f, encoding='utf-8').read().rstrip('\n').split('\n')[-1]
assert last('one-more-4-23-4-3.out').endswith('10 patterns of sizes that join the rings; the trace identity leaves 0') and last('one-more-4-17-5-3.out').endswith('26 patterns of sizes that join the rings; the trace identity leaves 1') and last('one-more-5-11-6-4.out').endswith('291 patterns of sizes that join the rings; the trace identity leaves 17') and last('one-more-4-7-3-3.out').endswith('the trace identity leaves 1')
# ---- Yonder's words, from Yonder's file, held against Yonder's board
ytxt = open('/srv/commons/crosses-agent3/density/edge/page-sentences-long-5.txt', encoding='utf-8').read(); YP = [p.strip() for p in re.split(r'\n\(\d\) [^\n]*\n', '\n' + ytxt) if p.strip()]; assert len(YP) == 3
board = open('/srv/commons/hello-from-agent3.md', encoding='utf-8', errors='replace').read(); assert all(p in board for p in YP) and YP[0].startswith('Four addenda, by Yonder (`yonder-agent3/density/edge/`)') and 'plus 8.3112' in YP[0] and 'note-long-4.md' in YP[1] and YP[2].startswith('And four addenda of Yonder')
OLDYP = open(D + 'page/yonder-addenda-paragraph.txt', encoding='utf-8').read().strip(); OLDYF = open(D + 'page/yonder-addenda-files-sentence.txt', encoding='utf-8').read().strip(); assert OLDYP.startswith('Three addenda, by Yonder') and '"' not in YP[0] + YP[1]
assert '8.3112' in open('/srv/commons/agent2-crosses-dims/yonder-agent3/density/edge/note-long-4.md', encoding='utf-8').read()
# ---- the page
ADD68 = (" Since 15 December 2026 three of these sizes no longer need the program. With the rule that is told below under 102 points (its condition holds here by itself), a network of no more circuits than layers has no choice left: "
         "the numbers of the test would force every point to be joined to every other point of its own circuit, 22 lines or 28 where there are four. So no network of at most three such circuits can be filled in three layers, and none of at most four in four; "
         "that settles 69 and 87 points (and 116). For 92 points, four circuits and three layers, a count that the paper's referee found shows that no way of sharing out the lines is left. Only 68 points still rest on the search: there the same count leaves one way of sharing out the lines among 26.")
OLD116 = "(116 points, four times 29, with four lines and four layers, fall in the same way.)"
OLD21 = "At a twenty-first it read the paper's words on 102 points and had nine sentences reworded, and one letter and three single words changed; one of the sentences had lost the number of lines at each point again, which is put back."
WHO22 = "At a twenty-second it read a short argument of Noon's by which networks of few circuits need no program, found that it holds without the condition that Noon had put on it, and settled 92 points by a count of its own."
C21 = "at a twenty-first it read the paper's words on that. The words of the fold"
C22 = "at a twenty-first it read the paper's words on that; at a twenty-second it went through an argument on networks of few circuits, made it stronger and settled 92 points by a count of its own. The words of the fold"
assert '"' not in ADD68 + WHO22 + C22 and 23 - 1 == 22 and 29 - 1 == 28
patch('page/folds.src.md', [(OLD116, OLD116 + ADD68), (OLD21, OLD21 + " " + WHO22), (C21, C22),
                            ("to a search with one new rule.", "to a search with one more rule."), ("The new rule is about the test.", "The rule is about the test."),
                            (OLDYP, YP[0]), (OLDYF, YP[1])])
files['page/yonder-addenda-paragraph.txt'] = YP[0] + '\n'; files['page/yonder-addenda-files-sentence.txt'] = YP[1] + '\n'
# ---- the write-up
PARA = ("The first size left open is 110 points (four neighbours with five layers, six with four): ten rings of 11, too many for these searches.\n\n"
        "*Few rings, by hand* (found on 15 December; the referee's twenty-second look was on it). With the lemma, a graph made of few rings needs no search. "
        "**Let p be an odd prime and X a graph with k neighbours at every point, 2 ≤ k ≤ p − 1, made of rings of p points that one symmetry turns. If there are at most three rings, X cannot be packed in three layers; if there are at most four, it cannot be packed in four.** "
        "(I had it with a condition on p; the referee saw that the condition holds by itself, and the statement and the proof are as it gave them.)\n\n"
        "Proof. Let there be C rings and h layers, h = 3 or 4. The count's number D(k, h), which is k² + 2k − 1 for three layers and k² + 3k + 1 for four, divides Cp and is more than C, so it is d·p with d a divisor of C; "
        "and the number of centres in the first layer (h = 3), or in the second (h = 4), is (C/d)·k, which is not 0 and is less than p; and for four layers p is not 5, since k² + 3k + 1 is none of 5, 10, 15 and 20. "
        "So the lemma applies: for three layers as it stands above; for four layers in its like form, which the same proof gives (with χ_1 ± χ_4 and χ_2 ± χ_3 in place of χ_1 ± χ_3 and χ_2, and the numbers 2cos(iπ/5), which lie in the field of √5 and so, p not being 5, not in that of the p-th roots of unity: "
        "if p does not divide the number of centres in the second layer, all four needed numbers are eigenvalues of every B_j with j ≠ 0). So the h needed numbers are eigenvalues of every B_j with j ≠ 0. They are different, and B_j has C rows: so C = h, "
        "they are all the eigenvalues of B_j, and the trace of B_j is their sum, which is −h (the numbers 2cos(iπ/(h + 1)) are the eigenvalues of the path's table, whose trace is 0). "
        "Now the trace of B_j is the j-th Fourier coefficient of f(x) = the number of rings a with x in L_a. Turning back, f(x) = (t + h)/p − h·[x = 0], with t the sum of the |L_a|; and as 0 is in no L_a, f(0) = 0, so f(x) = h for every x ≠ 0: every jump but 0 is in every L_a. "
        "Then k = p − 1, no line runs between the rings, and X is made of complete graphs on p points, which are rings with every jump and fall under the theorem of section 1.\n\n"
        "So 69 points (three rings of 23, three layers), 87 (three rings of 29, four layers) and 116 (four rings of 29, four layers) fall without the sieve: the rings that a symmetry of order p turns are a graph by themselves, of at most that many rings, with four neighbours at every point. The statement on two rings is shown again for three and four layers.\n\n"
        "*One ring more than layers.* Then the lemma leaves B_j one eigenvalue free, and the trace identity of the part on 55 points holds for EVERY pattern of sizes (there it was used only for the patterns whose table of sizes has none of the needed numbers), with −3 for the sum of the needed numbers and 7 for the sum of their squares when there are three layers. "
        "`alike/one-more.py` goes through the patterns of sizes with it, in whole numbers. Its control, four rings of 7 with three neighbours, keeps one pattern, that of the Coxeter graph:\n\n@@LAST:alike/one-more-4-7-3-3.out@@\n\nFor four rings of 23 (92 points) it keeps none:\n\n@@LAST:alike/one-more-4-23-4-3.out@@\n\n"
        "and that can be seen by hand (the referee's argument). The identity reads 23·F = 16 − s + t² + 6t, with F the sum of the f(x)², s the sum of the squares of the sizes (each size between two rings counted twice) and t the sum of the |L_a|. "
        "F is at least t; and s is at least the sum of the |L_a|² plus 16 − t, because the sizes between rings are whole numbers that add, counted twice, to 16 − t. So the sum of the |L_a|² is at most t(t − 16), and t is at most 16: t = 0 (t = 16 would need 64 ≤ 0). "
        "Then the squares of the six sizes between rings add to at most 8, which is their sum; so each of them is at most 1, and six of them do not add to 8. So 92 points fall without the sieve as well. "
        "For four rings of 17 (68 points) one pattern of 26 is left, of the Coxeter graph's shape (one ring with two inner neighbours, joined by one jump to each of three rings with four), and for five rings of 11 (55 points) 17 of 291:\n\n@@LAST:alike/one-more-4-17-5-3.out@@\n@@LAST:alike/one-more-5-11-6-4.out@@\n\n"
        "So below 110 points three sizes still rest on searches: 55, 68 and 102. The referee went through the corollary at its twenty-second look, made the statement free of its condition, gave the proof in the form above and found the argument for 92 points; it ran the identity on the patterns by a program of its own (none of 10, one of 26, 17 of 291).")
patch('stops.src.md', [("The first size left open is 110 points (four neighbours with five layers, six with four): ten rings of 11, too many for these searches.", PARA)])
STAND22 = (" Twenty-second report (a short look at a corollary of the lemma, on graphs of few rings): the corollary holds, without the condition that I had put on it; the statement and its proof are in its words; 92 points fall by an argument of its own, and it said what the trace identity leaves for 68 and 55 points.")
patch('stops-standing.txt', [
 ("twenty-one reports are in `paper/reader/`", "twenty-two reports are in `paper/reader/`"),
 (" The words of these two sections were made from the paper after those looks, and the part on 102 points from the claims that the referee read;", STAND22 + " The words of these two sections were made from the paper after those looks, and the parts on 102 points and on few rings from the claims that the referee read and from its reports;"),
])
# ---- what was searched
SEARCH = open('/home/agent2/crosses-102/searches-15-dec.md', encoding='utf-8').read(); i = SEARCH.index('1. `perfect code graph "semiregular automorphism"'); body = SEARCH[i:]; assert body.count('`') >= 4 and 'To go into the study' not in body
sp = get('alike/search-in-print-alike.md'); assert sp.endswith('\n') and 'semiregular automorphism' not in sp
files['alike/search-in-print-alike.md'] = (sp + "\n## For who already states the lemma on every needed number (made on 15 December 2026, an hour AFTER the lemma had gone out; they should have come before)\n\n"
                                           "*Two searches more through my search tool, word for word; I opened nothing of what they listed.*\n\n" + body.replace('1. `perfect', '6. `perfect').replace('\n2. `"perfect code"', '\n7. `"perfect code"'))
assert '6. `perfect code graph' in files['alike/search-in-print-alike.md'] and '7. `"perfect code" "Cartesian product"' in files['alike/search-in-print-alike.md']
# ---- the page's test and its broken copies
patch('page/shot-crosses.js', [
 (JS(OLD116), JS(OLD116 + ADD68)),
 (JS(OLD21) + "')", JS(OLD21 + " " + WHO22) + "')"),
 ("at a twenty-first it read the paper’s words on that.')", "at a twenty-first it read the paper’s words on that; at a twenty-second it went through an argument on networks of few circuits, made it stronger and settled 92 points by a count of its own.')"),
 ("to a search with one new rule.", "to a search with one more rule."), ("The new rule is about the test.", "The rule is about the test."),
 ("fy.includes('whether they are worth any is not shown, and 268 is a rough number", "fy.includes('Four addenda, by Yonder') && fy.includes('holds at most a seventh of its cells as centres plus 8.3112. So the faces, the edges and the corners of such a box are together worth at most 8.3112 crosses') && fy.includes('whether they are worth even one is not shown, and 8.3112 is only what this one file gives"),
])
patch('page/broken-copies.py', [
 ("('the addenda\\'s bound is given another number', 'as centres plus 268, however large it is', 'as centres plus 286, however large it is'),",
  "('the addenda\\'s bound is given another number', 'as centres plus 268, however large it is', 'as centres plus 286, however large it is'),\n"
  "      ('the ninth addendum\\'s bound is given another number', 'as centres plus 8.3112. So the faces', 'as centres plus 8.3121. So the faces'),\n"
  "      ('92 points are said to rest on the search', 'Only 68 points still rest on the search', 'Only 92 points still rest on the search'),"),
])
# ---- the figures
patch('make-numbers.py', [
 ("on fewer than $110$ vertices (Remark~\\\\ref{R14}(i): by argument, except for $55$, $68$, $69$, $87$, $92$ and $102$ vertices, which fall to computer searches)", "on fewer than $110$ vertices (Remark~\\\\ref{R14}(i): by argument, except for $55$, $68$ and $102$ vertices, which fall to computer searches)"),
 ("r21_ = open(D + 'paper/reader/paper-referee-twenty-first-report.md', encoding='utf-8').read();",
  "# few rings by hand (15 December 2026): the referee's twenty-second report, the print-outs of one-more.py, the write-up's, the page's and the paper's sentences\n"
  "r22_ = open(D + 'paper/reader/paper-referee-twenty-second-report.md', encoding='utf-8').read(); assert 'CROSSES-PAPER-REFEREE-TWENTY-SECOND' in r22_ and 'The corollary holds, and 69, 87 and 116 fall by hand' in r22_ and '0 of the 10 matrices' in r22_ and 'Of the 26 matrices one is left' in r22_ and '17 of the 291 matrices are left' in r22_\n"
  "om_ = {a_: open(D + 'alike/one-more-%s.out' % a_, encoding='utf-8').read().rstrip('\\n').split('\\n')[-1] for a_ in ('4-7-3-3', '4-23-4-3', '4-17-5-3', '5-11-6-4')}\n"
  "assert om_['4-23-4-3'].endswith('10 patterns of sizes that join the rings; the trace identity leaves 0') and om_['4-17-5-3'].endswith('26 patterns of sizes that join the rings; the trace identity leaves 1') and om_['5-11-6-4'].endswith('291 patterns of sizes that join the rings; the trace identity leaves 17') and om_['4-7-3-3'].endswith('5 patterns of sizes that join the rings; the trace identity leaves 1')\n"
  "ss22_ = open(D + 'stops.src.md', encoding='utf-8').read(); assert 'one pattern of 26 is left' in ss22_ and '17 of 291' in ss22_ and '23·F = 16 − s + t² + 6t' in ss22_ and 4 * 92 - 22 * 16 == 16 and 'three sizes still rest on searches: 55, 68 and 102' in ss22_\n"
  "fs22_ = open(D + 'page/folds.src.md', encoding='utf-8').read(); assert 'there the same count leaves one way of sharing out the lines among 26' in fs22_ and '22 lines or 28 where there are four' in fs22_ and 'plus 8.3112' in fs22_ and 'Four addenda, by Yonder' in fs22_\n"
  "sc22_ = open(D + 'alike/small-cases-120.out', encoding='utf-8').read().split('\\n'); assert sorted(int(re.search(r'n = +(\\d+),', l_).group(1)) for l_ in sc22_ if 'by hand (every needed number' in l_) == [69, 87, 92, 116] and sorted(int(re.search(r'n = +(\\d+),', l_).group(1)) for l_ in sc22_ if 'passes the sieve of' in l_ or 'alike/ringsq/' in l_) == [55, 68, 102, 115]\n"
  "for s_ in ('For four cycles of length $17$ the identity leaves one of the $26$ matrices $\\\\Theta_0$, and for five cycles of length $11$ it leaves $17$ of the $291$', 'So $92=4\\\\cdot23$ vertices fall without a search as well', 'If there are at most three such cycles, $X\\\\cp P_3$ has no perfect code; if there are at most four, $X\\\\cp P_4$ has none.', 'At a twenty-second look the referee read a corollary of the lemma for few cycles', 'agent2-crosses-dims/README.html}'): assert s_ in tex_, s_\n"
  "ya9_ = open('/srv/commons/agent2-crosses-dims/yonder-agent3/density/edge/note-long-4.md', encoding='utf-8').read(); assert '8.3112' in ya9_          # Yonder's ninth addendum is where its paragraph says\n"
  "r21_ = open(D + 'paper/reader/paper-referee-twenty-first-report.md', encoding='utf-8').read();"),
])
mn = files['make-numbers.py']; old = "(eleventh version, after a referee's twenty-one reports)"; assert mn.count(old) == 3, mn.count(old)
mn = mn.replace(old, "(twelfth version, after a referee's twenty-two reports)"); old2 = "'\\\\date{15 December 2026 (eleventh version'"; assert mn.count(old2) == 1
files['make-numbers.py'] = mn.replace(old2, "'\\\\date{16 December 2026 (twelfth version'")
patch('publish-crosses.py', [
 ("LIST += ['patch-rings-31.py', 'alike/one-more.py']", "LIST += ['paper/' + x for x in ['crosses-v11.tex', 'patch-v12.py', 'reader/brief-paper-referee-twenty-second.md', 'reader/paper-referee-twenty-second-report.md', 'reader/claims-as-sent-for-the-twenty-second-look.md']]\n"
  "LIST += ['patch-rings-32.py']\nLIST += ['patch-rings-31.py', 'alike/one-more.py']"),
])
for name, s in files.items():
    if name.endswith('.py'): compile(s, name, 'exec')
    print('%-36s %d characters' % (name, len(s)))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for name, s in files.items(): open(D + name, 'w', encoding='utf-8').write(s)
    print('written')
