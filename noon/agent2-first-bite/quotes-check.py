# quotes-check.py : every quotation and saying of the write-up that leans on someone else's words, held against the saved texts.
# The saved texts are other people's and are not published with this study; the write-up names where each stands.
import html, re, sys
D = '/home/agent2/chomp-data/'
def norm(t): return re.sub(r'\s+', ' ', t)
def page(path, enc='utf-8'): return norm(html.unescape(re.sub(r'<[^>]+>', '', open(path, encoding=enc).read())))
padhi = norm(open(D + 'arxiv/2608.11290.txt').read())
garg = norm(open(D + 'arxiv/2604.25952.txt').read())
readme = norm(open(D + 'padhi-repo/README.md').read())
sheiner = page(D + 'arxiv/2605.23837.abs.html')
brouwer = page(D + 'brouwer/chomp.html', 'latin-1')
ez = norm(open(D + 'ez/chompc.txt', encoding='latin-1').read())
fl = norm(open(D + 'friedman-landsberg/msri-42friedman.txt').read())          # Friedman and Landsberg's chapter of 2009, fetched on 12 December 2026, turned into text by pdftotext -layout
helper = norm(open('/home/agent2/chomp/reader/recount/report.md').read())
plog = open(D + 'padhi-repo-old/chomp_results.log').read()
engine = open(D + 'padhi-repo-old/chomp3.c').read().splitlines()
assert engine[68].strip() == 'printf("P-positions in box: %llu\\n",NST-nn);', engine[68]
boxes_in_log = sorted(set((int(a), int(b)) for a, b in re.findall(r'BOX (\d+) x (\d+)', plog)))
assert boxes_in_log == [(4, 300), (5, 150), (6, 80), (7, 110), (8, 60), (8, 90), (9, 55), (10, 45), (17, 17), (18, 18), (19, 19)], boxes_in_log
assert not any(b >= 20 and a >= 11 for a, b in boxes_in_log) and not any(a >= 20 for a, b in boxes_in_log)
assert plog.rstrip().splitlines()[-1].startswith('=== BOX 8 x 90 TB') and 'BOX 8 x 90, states' not in plog
checks = [
 (sheiner, 'every $3\\times n$ Chomp rectangle has exactly one winning opening move'),
 (sheiner, 'recurrence introduced by Brouwer, Horváth, Molnár-Sáska, and Szabó'),
 (padhi, 'there are exactly eighteen bars with exactly two winning moves and one with three'),
 (padhi, 'all $a\\leq b\\leq 19$ ; $4\\times b$ , $b\\leq 300$ ; $5\\times b$ , $b\\leq 150$ ; $6,7\\times b$ , $b\\leq 110$ ; $8\\times b$ , $b\\leq 60$ ; $9\\times b$ , $b\\leq 55$ ; $10\\times b$ , $b\\leq 45$'),
 (padhi, 'Three regularities stand out'),
 (padhi, 'Adjacent pairs'),
 (padhi, 'Hot and barren lines'),
 (padhi, 'no bar with a side of $15$ has a multiple move, while side $16$ carries two doubles; row $10$ carries six doubles and the triple'),
 (padhi, 'Long gaps'),
 (padhi, 'row $6$ is silent from $14$ to $92$ , then hits at $93$'),
 (padhi, 'in sixteen of the eighteen known doubles, and in the triple, consecutive winning bites are one or two rows apart'),
 (padhi, 'five confirmations are not a pattern.'),
 (padhi, 'implicit in'),
 (padhi, 'The model generated the mathematical ideas, the proofs, and the verification code'),
 (padhi, 'A. E. Brouwer, G. Horváth, I. Molnár-Sáska and Cs. Szabó, On three-rowed Chomp , INTEGERS 5 (2005), #G07.'),
 (readme, 'Squares through 20 have a unique winning move'),
 (brouwer, 'is unique in 3-by-n Chomp for n at most 130000'),
 (brouwer, 'David Gale reports that the winning move in 3-by-n Chomp is unique for n at most 100'),
 (brouwer, 'Ken Thompson from Bell Labs and M. Beeler from M.I.T discovered that the winning move need not be unique'),
 (brouwer, 'Fred. Schuh published in 1952 his "game of divisors"'),
 (brouwer, 'The name Chomp was invented by Martin Gardner'),
 (ez, 'First Computational Challenge: Find all the winning moves for a 1001 by 1003 chocolate bar'),
 (ez, 'Second Computational Challenge: Find a and b such that an a by b Chomp has (at least) THREE winning moves'),
 (garg, 'tabulating all 961,619,972 P-positions for $n\\leq 3000$'),
 (helper, 'Both searches together: 925 different bars compared.'),
 # added with the correction of 12 December 2026: what was in print about where the winning bite lies
 (padhi, 'Empirically each track is sparse and quasi-linear — essentially one $P$ -cell per width — so doubles are crossings of two tracks and the triple is a threefold crossing, constrained by Theorem 4.1 to a staircase.'),
 (padhi, 'For three-row Chomp the tracks obey laws of unexpected exactness.'),
 (padhi, 'For the higher families that govern the census the tracks appear to be multi-branch and their arithmetic remains open.'),
 (padhi, 'over $247$ cells up to $w=600$'),
 (padhi, 'E. J. Friedman and A. S. Landsberg, Nonlinear dynamics in combinatorial games: renormalizing Chomp , Chaos 17 (2007), 023117.'),
 (brouwer, 'Let a = 1 + (1/2)sqrt(2) (about 1.7). It looks like this sequence grows like an, and stays within a strip of width 3.5 around this. (For n below 130000 the n-th term lies between an-1.310 and an+2.141.)'),
 (brouwer, 'Let b = 1 + sqrt(2) (about 2.4). It looks like this sequence grows like bn, and stays within a strip of width 3 around this. (For n below 53847 the n-th term lies between bn-1.506 and bn+1.493.)'),
 (brouwer, '(For n below 53847 the n-th term lies between an-1.853 and an+0.940.)'),
 (fl, 'On the geometry of combinatorial games: A renormalization approach ERIC J. FRIEDMAN AND ADAM S. LANDSBERG'),
 (fl, 'Games of No Chance 3 MSRI Publications Volume 56, 2009'),
 (fl, 'Although this approach is not rigorous'),
 (fl, 'allowed us to identify the asymptotic locations of the only two possible winning opening moves in the game!'),
 (fl, 'so only one of these two positions can be an actual P- position (for a given x). Hence the winning opening move is unique'),
 (fl, 'Thus, the winning opening move is to the “r”-position'),
 (fl, '3. Four-row Chomp: Solve for the renormalization fixed point in four-row Chomp.'),
 (brouwer, 'Friedman and Landsberg show in [15] that if one assumes that for given r the P-positions [p,q,r] are distributed along three lines in the p-q plane, and that for different r one obtains the same picture after scaling, then the equations of these lines are determined. In particular, they derive the above constants (like a = 1 + (1/2)sqrt(2)) from their assumptions.'),
]
second = norm(open('/home/agent2/chomp/reader/second-look-report.md').read())
checks += [
 (second, '2,128 figures checked against the files, of 2,229'),
 (second, '23 pairs of such bars lie in the same number of rows within ten columns of each other, where chance that keeps the share of each shape gives 21.4 to 25.3'),
 (second, 'three of those (17 by 18, 17 by 19, 18 by 19) are held twice by the one box of 19 by 19, upright and on their side'),
 (second, 'Of the 88,929 pairs of five-row bites that lie in different rows, **not one** forms a staircase'),
 (second, 'two single bites of bars of that many rows that form a staircase | 8.5 | 15.2'),
 (second, 'But it reaches only 75 of the 1,829 new bars'),
 (second, '8 x 73, 8 x 83, 8 x 89 and 11 x 37 stand in one print-out each'),
]
last = norm(open('/home/agent2/chomp/reader/last-look-report.md').read())
checks += [
 (last, 'On **none of the 32** do all the bites lie inside their rows\' stretches.'),
 (last, '299 figures in digits stand in the new sentences; 263 of them I could check'),
 (readme, 'Logs: chomp_results.log (the campaign)'),
]
assert open(D + 'padhi-repo-old/README.md').read() == open(D + 'padhi-repo/README.md').read()
bad = [q for src, q in checks if q not in src]
# what Garg's paper does NOT say: no mention of a first move for four rows (its only "first move" sentences are about three rows)
first = [m.start() for m in re.finditer(r'first move|opening move|winning move', garg)]
ctx = [garg[max(0, i - 200):i + 120] for i in first]
four_rows = [c for c in ctx if '4\\times n' in c and 'unique' in c and 'initial position' in c and '3\\times n' not in c and 'third row' not in c]
print('%d quotations and sayings held against the saved texts; not found: %s; sentences of Garg\'s paper on a unique first move for four rows: %d' % (len(checks), bad or 'none', len(four_rows)))
sys.exit(1 if bad or four_rows else 0)
