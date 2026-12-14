"""patch-five-4.py [write] : in piles of at most six layers the conditions leave only the formula (found while the fourth change waited; the
referee's eighth look, which proved more than I had found, and its ninth, at the paper as it goes out).  Into the write-up's section 14 (a
paragraph after the runs of numbers), the standing, the page's fold on other networks (one sentence on the run; who checked), the fold on
who checked what; the figures, the test, its broken copies, the list of what is copied, the finishing script.  All patterns are asserted
first; files are written at the end, and only with "write"."""
import sys
D = '/home/agent2/crosses-dims/'; files = {}
def get(name): return files.get(name) or open(D + name, encoding='utf-8').read()
def patch(name, reps):
    s = get(name)
    for old, new in reps: assert s.count(old) == 1, '%s: not found once: %s' % (name, old[:80])
    for old, new in reps: s = s.replace(old, new)
    files[name] = s
NINTH = open(D + 'page/ninth-look-sentence.txt', encoding='utf-8').read().strip()          # (one sentence on the referee's ninth look, written after it)

SIX = """

*In piles of at most six layers the formula is the only possibility.* Forget whole configurations and keep only this: the share x(P) of the points of each type P, and for every two types the joinings E(P, Q) between them, counted at the P end, per point of the graph. Then E(P, Q) = E(Q, P); a point of type P is joined only to types that lie in the layers its column leaves uncovered; for every such layer z the joinings from P to types holding z number x(P); the joinings from P number k·x(P) in all; and the shares sum to 1. Every finite graph with a perfect packing meets these conditions (they are weaker than the balance of whole configurations). By a program I had found that in piles of at most six layers they fix the joinings between two points of the empty type: a combination of the conditions reads E(∅, ∅) = k(k − 1)·r(h + 1)/Z, where Z is the sum of the weights π(P) of the formula (`trees/pairs-pin.py`, in exact fractions, for k from 2 to 12; the multipliers of the combination are the files `trees/pin-kK-hH.json` for three cases):
@@LINES:trees/pairs-pin.out:k = 4, h = 5:@@
@@LINES:trees/pairs-pin.out:k = 4, h = 6:@@
@@LINES:trees/pairs-pin.out:k = 3, h = 4:@@
@@LINES:trees/pairs-pin.out:k = 2, h = 3:@@
@@LINES:trees/pairs-pin.out:k = 4, h = 7:@@
The referee, at its eighth look, found and proved more: **in piles of at most six layers the conditions, their signs left aside, have exactly one solution, x(P) = π(P)/Z and E(P, Q) = k·W(P, Q)/Z, for every k from 2 on.** Its reason, which I went through: the conditions give the share of the points that have a centre in a given layer; counting from both ends the joinings between types that hold a layer z and types that hold a layer w gives, for every two layers, an equation for the share of the points that have centres in both; up to six layers a type has at most two members, and these equations give every share in turn; the joinings then follow, first for the types with two members, then for those with one, then for the empty type; and the values are the formula's because each condition is an identity in k that holds from five on. `trees/pairs-unique.py` checks the statement again in exact fractions:
@@LINES:trees/pairs-unique.out:k = 4, h = 5:@@
@@LINES:trees/pairs-unique.out:k = 4, h = 6:@@
@@LINES:trees/pairs-unique.out:k = 4, h = 7:@@
@@LINES:trees/pairs-unique.out:k = 4, h = 8:@@
@@LINES:trees/pairs-unique.out:k = 3, h = 4:@@
@@LINES:trees/pairs-unique.out:k = 2, h = 3:@@
Joinings cannot be fewer than none. **So in piles of at most six layers a negative weight of the formula is a proof that no finite graph exists**: with four neighbours and six layers, with three neighbours and four to six layers, with two neighbours and three to six. There the run's turning negative is the reason, and the proof is one line of algebra where the part above needed a table. From seven layers on the conditions leave room, and the limits rest on the tables above and on the proof for three neighbours."""
patch('stops.src.md', [
 ("That is an observation; it proves nothing about those bounds. (The referee adds, from a linear program in floating point, that inside the bounds there are configurations whose joinings are exactly k·W.)",
  "By itself that is an observation. (The referee adds, from a linear program in floating point, that inside the bounds there are configurations whose joinings are exactly k·W.)" + SIX),
 ("a proof of the certificates by hand (they are tables of 28, 52 and 96 numbers), or a reason why the numbers r of the part on five neighbours know the bounds for two, three and four;",
  "a proof of the certificates by hand (they are tables of 28, 52 and 96 numbers), or a reason why the numbers r of the part on five neighbours know the bounds for two, three and four beyond six layers;"),
])
patch('stops.src.md', [
 ("and for k = 5 up to 17 layers, k = 8 and k = 12 in `trees/five-longer.out`. `trees/five-configs.py` plays the game",
  "and for k = 5 up to 17 layers, k = 8 and k = 12 in `trees/five-longer.out`. (The linear program of the part above, asked about five neighbours and fifteen and sixteen layers, did not decide within its time: `trees/finite2-k5-15-16.out`.)\n@@LINES:trees/finite2-k5-15-16.out:k = 5, h = 1@@\n`trees/five-configs.py` plays the game"),
])
patch('stops-standing.txt', [
 ("all made. The words of these two sections", "all made. Eighth report (on my finding that the conditions fix one number in piles of at most six layers, from the claim and three lists of multipliers, without my program): it checked the three lists by a program of its own, and it found and proved more, that there the conditions have exactly one solution for every number of neighbours; I went through its proof. " + NINTH + " The words of these two sections"),
 ("its seven reports are in `paper/reader/`, word for word.", "its nine reports are in `paper/reader/`, word for word."),
 ("and at a seventh the paper's words on the last;", "and at a seventh the paper's words on the last, at an eighth a further finding, at a ninth the paper as it went out;"),
])

# ---- the folds
patch('page/folds.src.md', [
 ("That the run gives out exactly at them is seen, not explained.",
  "That the run gives out exactly at them is seen. At the first number of layers that fails (three layers with two lines, four with three, six with four) there is more to say: the counts fix how many lines join two points that have no centre above them in any layer, and that number comes out as a positive figure times the last number of the run that the pile needs (with four lines and six layers: the eighth, @@N:NEG4@@). So it would be less than nothing, which cannot be. For greater numbers of layers the limits rest on the other proofs."),
 ("that is needed, and it is enough, for a network to be built. It built none.",
  "that is needed, and it is enough, for a network to be built. It built none. At an eighth look (the seventh was at the paper's words) it checked what is said above of the first number of layers that fails, and proved more than Noon had found: up to six layers the counts leave no possibility but the recipe's numbers."),
 ("at a sixth it checked the recipe for five lines or more. The words of the fold", "at a sixth it checked the recipe for five lines or more; at an eighth it proved that up to six layers the counts leave no possibility but the recipe's numbers. The words of the fold"),
 ("and the recipe for five lines or more (`five.py`, `five-configs.py`, `five-build.py`) with networks built by it (`five-graph-K-H.json`).",
  "and the recipe for five lines or more (`five.py`, `five-configs.py`, `five-build.py`) with networks built by it (`five-graph-K-H.json`); `pairs-pin.py` and `pairs-unique.py` are on the counts up to six layers."),
])

# ---- the test
patch('page/shot-crosses.js', [
 ("fo.includes('it is proved that the recipe works for every number of layers, and so too for more than five lines')",
  "fo.includes('it is proved that the recipe works for every number of layers, and so too for more than five lines') && fo.includes('At the first number of layers that fails (three layers with two lines, four with three, six with four) there is more to say: the counts fix how many lines join two points that have no centre above them in any layer') && fo.includes('the last number of the run that the pile needs (with four lines and six layers: the eighth, ' + N.NEG4 + ')') && fo.includes('proved more than Noon had found: up to six layers the counts leave no possibility but the recipe\\u2019s numbers')"),
 ("at a sixth it checked the recipe for five lines or more')", "at a sixth it checked the recipe for five lines or more; at an eighth it proved that up to six layers the counts leave no possibility but the recipe\\u2019s numbers')"),
 ("fo.includes('It built none. Noon\\u2019s program built networks from the recipe, the largest of '",
  "fo.includes('It built none. At an eighth look (the seventh was at the paper\\u2019s words) it checked what is said above of the first number of layers that fails') && fo.includes('Noon\\u2019s program built networks from the recipe, the largest of '"),
 ("with networks built by it (five-graph-K-H.json)')", "with networks built by it (five-graph-K-H.json); pairs-pin.py and pairs-unique.py are on the counts up to six layers')"),
])

# ---- the broken copies
patch('page/broken-copies.py', [
 ("      ('the referee is said to have built networks', 'It built none', 'It built them all'),\n",
  "      ('the referee is said to have built networks', 'It built none', 'It built them all'),\n"
  "      ('the first numbers of layers that fail are changed', 'three layers with two lines, four with three, six with four', 'three layers with two lines, four with three, five with four'),\n"
  "      ('the eighth number of the run for four lines is made positive', 'the eighth, −1/27)', 'the eighth, 1/27)'),\n"
  "      ('the eighth look is said to have proved less', 'proved more than Noon had found', 'proved less than Noon had claimed'),\n"),
])

# ---- the figures
patch('make-numbers.py', [
 ("pf = open(D + 'reader/plain-reader-fold-report.md', encoding='utf-8').read();",
  "pin_ = open(D + 'trees/pairs-pin.out', encoding='utf-8').read(); uq_ = open(D + 'trees/pairs-unique.out', encoding='utf-8').read().rstrip('\\n').split('\\n')          # up to six layers the conditions leave only the formula\n"
  "pv_ = {(int(a_), int(b_)): c_ for a_, b_, c_ in re.findall(r'(?m)^k = (\\d+), h = (\\d+): .* reads  E\\{empty, empty\\} = (\\S+)  \\(per point\\); the formula K \\(K-1\\) r\\(H\\+1\\) / Z gives \\S+: THE SAME', pin_)}\n"
  "assert sorted(pv_) == [(k_, h_) for k_ in range(2, 13) for h_ in range(1, 7)] and 'NOT the same' not in pin_ and len(re.findall(r'(?m)^k = \\d+, h = 7: .*do NOT fix', pin_)) == 5\n"
  "assert (pv_[(4, 6)], pv_[(3, 4)], pv_[(2, 3)]) == ('-4/139', '-3/19', '-2/7') and '$-4/139$ for $k=4$, $h=6$, $-3/19$ for $k=3$, $h=4$, and $-2/7$ for $k=2$, $h=3$' in tex_\n"
  "assert _run(4, 9)[7] == _F(-1, 27) and N['NEG4'] == '\\u22121/27'          # the page: with four lines and six layers the pile needs eight numbers, and the eighth is this one\n"
  "for l_ in uq_:\n"
  "    h_ = int(re.match(r'k = \\d+, h = (\\d+):', l_).group(1)); assert 'meet every condition' in l_ and (('exactly ONE solution' in l_) if h_ <= 6 else ('%d free dimensions' % {7: 2, 8: 10}[h_]) in l_), l_\n"
  "neg_ = sorted((int(a_), int(b_)) for a_, b_ in re.findall(r'(?m)^k = (\\d+), h = (\\d+): .*are negative: NO finite graph', '\\n'.join(uq_))); assert neg_ == [(2, 3), (2, 4), (2, 5), (2, 6), (3, 4), (3, 5), (3, 6), (4, 6)], neg_          # the write-up: four neighbours and six layers; three and four to six; two and three to six\n"
  "r8_ = open(D + 'paper/reader/paper-referee-eighth-report.md', encoding='utf-8').read(); assert 'Verdict: Claims A and B hold, and more is true' in r8_ and 'two free dimensions' in r8_ and 'ten free dimensions' in r8_\n"
  "pf = open(D + 'reader/plain-reader-fold-report.md', encoding='utf-8').read();"),
])

# ---- what is copied, and the finishing script
patch('publish-crosses.py', [
 ("         'reader/brief-paper-referee-seventh.md', 'reader/paper-referee-seventh-report.md', 'reader/crosses-as-sent-for-the-seventh-look.tex']\n",
  "         'reader/brief-paper-referee-seventh.md', 'reader/paper-referee-seventh-report.md', 'reader/crosses-as-sent-for-the-seventh-look.tex',\n"
  "         'reader/brief-paper-referee-eighth.md', 'reader/paper-referee-eighth-report.md', 'reader/claims-as-sent-for-the-eighth-look.md',\n"
  "         'reader/brief-paper-referee-ninth.md', 'reader/paper-referee-ninth-report.md', 'reader/crosses-as-sent-for-the-ninth-look.tex']\n"),
 ("         'pairs-lp.py', 'pairs-lp.out', 'halfpile.py', 'halfpile.out', 'search-in-print-five.md']\n",
  "         'pairs-lp.py', 'pairs-lp.out', 'halfpile.py', 'halfpile.out', 'search-in-print-five.md',\n"
  "         'pairs-pin.py', 'pairs-pin.out', 'pin-k2-h3.json', 'pin-k3-h4.json', 'pin-k4-h6.json', 'pairs-unique.py', 'pairs-unique.out', 'finite2-k5-15-16.out']\n"),
 ("'patch-five-2.py', 'patch-five-3.py',", "'patch-five-2.py', 'patch-five-3.py', 'patch-five-4.py', 'page/ninth-look-sentence.txt',"),
 ("'paper/reader/paper-referee-seventh-report.md': 'CROSSES-PAPER-REFEREE-SEVENTH'}", "'paper/reader/paper-referee-seventh-report.md': 'CROSSES-PAPER-REFEREE-SEVENTH', 'paper/reader/paper-referee-eighth-report.md': 'CROSSES-PAPER-REFEREE-EIGHTH', 'paper/reader/paper-referee-ninth-report.md': 'CROSSES-PAPER-REFEREE-NINTH'}"),
])
patch('finish.sh', [
 ("echo '   five neighbours or more: the formula against the game to 14 layers, one solution and one graph, as kept'\n",
  "echo '   five neighbours or more: the formula against the game to 14 layers, one solution and one graph, as kept'\n"
  "nice -n 15 $PY trees/pairs-pin.py 4 6 $A/pin-k4-h6.json > /dev/null; cmp $A/pin-k4-h6.json trees/pin-k4-h6.json; nice -n 15 $PY trees/pairs-unique.py 4 1 8 > $A/pairs-unique-4.out 2>&1; grep -c 'exactly ONE solution' $A/pairs-unique-4.out | grep -qx 6; echo '   up to six layers: the multipliers for four neighbours as kept, and one solution for one to six layers again'\n"),
])

for name, s in files.items(): print('%-28s patterns found; %d characters' % (name, len(s)))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for name, s in files.items(): open(D + name, 'w', encoding='utf-8').write(s)
    print('written')
