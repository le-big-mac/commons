# A look made after the sealed scoring of the other spellings: for each pair that stands clear, the share of its second form on the pages that the standard table (the Norton facsimile's
# attributions, as tabulated on Pervez Rizvi's site) gives wholly to each compositor.  None of this was sealed.
# usage: python3 -I after_more.py   (reads ~/folio/more/score_more.out for the list of clear pairs, ~/folio/out, ~/folio/ref/attributions.tsv)
import sys, os, re, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'src'))
import folio as F, pairs as P
HOME = os.path.expanduser('~'); OUT = HOME + '/folio/out'; S = open(HOME + '/folio/more/score_more.out', encoding='utf-8').read()
blk = S[S.index('the pairs that stand clear, largest first'):S.index('of the pairs that stand clear, beta above nought')]
clear = [(m.group(1), m.group(2), float(m.group(3))) for m in re.finditer(r"^\s+(\S+?)/(\S+)\s+([+-][\d.]+) \(", blk, re.M)]
kin = [("he's", "hee's", None), ("here's", "heere's", None), ('does', "do's", None), ('do', 'doe', None), ('go', 'goe', None), ('here', 'heere', None)]
allp = [(a, b) for a, b, _ in clear + kin]; pages, counts, _ = F.load(OUT, ('l', 'p'), allp); Q = F.quires(); start = {n: (s, k, r) for n, s, k, r in Q}
NAME = {'chi-gg': 'gg (histories)', 'x': 'x (histories)', 'chi': 'Troilus, first leaves', 'pilcrow': '¶', 'pilcrow-pilcrow': '¶¶', 'pilcrow-pilcrow-pilcrow': '¶¶¶', 'gg': 'gg (tragedies)'}
man = collections.defaultdict(lambda: {1: set(), 2: set()})
for play, quire, page, hin, nor, comp, t0, t1, tc in [l.rstrip('\n').split('\t') for l in open(HOME + '/folio/ref/attributions.tsv', encoding='utf-8')][1:]:
    m = re.match(r'^(.*?)-?(\d)([rv])(?:-([ab]))?', page)
    if nor != 'Y' or not m or NAME.get(quire, quire) not in start: continue
    img = start[NAME.get(quire, quire)][0] + 2 * (int(m.group(2)) - 1) + (1 if m.group(3) == 'v' else 0)
    for col in ((1, 2) if not m.group(4) else ((1,) if m.group(4) == 'a' else (2,))): man[img][col].add(comp.rstrip('?'))
MEN = ['A', 'B', 'C', 'D', 'E']; tot = {w: [[0, 0] for _ in allp] for w in MEN}
for (img, col), c in counts.items():
    who = man[img][col] if img in man else set()
    if len(who) == 1 and next(iter(who)) in tot:
        for i, (a, b) in c.items(): tot[next(iter(who))][i][0] += a; tot[next(iter(who))][i][1] += b
sh = lambda w, i: (tot[w][i][1] / sum(tot[w][i]) if sum(tot[w][i]) else float('nan'), sum(tot[w][i]))
print('the share of the second form, in 100, in columns the table gives wholly to each compositor (tokens of the pair there); "." where there are fewer than 5 tokens')
print(f'   {"pair":22s} {"beta":>6s}   ' + '   '.join(f'{w:>9s}' for w in MEN))
def row(i, a, b, beta):
    cells = []
    for w in MEN:
        s, n = sh(w, i); cells.append(f'{"  ." if n < 5 else f"{100 * s:3.0f}"} ({n:4d})')
    print(f'   {a + "/" + b:22s} {"" if beta is None else f"{beta:+.2f}":>6s}   ' + '   '.join(cells))
for i, (a, b, beta) in enumerate(clear): row(i, a, b, beta)
print('   the three words and the kin:')
for j, (a, b, beta) in enumerate(kin): row(len(clear) + j, a, b, beta)
agree = 0; n_ab = 0; lines = []
for i, (a, b, beta) in enumerate(clear):
    (sa, na), (sb, nb) = sh('A', i), sh('B', i)
    if na >= 5 and nb >= 5: n_ab += 1; ok = (sa > sb) == (beta > 0); agree += ok; lines.append((a, b, beta, sa, sb, ok))
print(f'\npairs that stand clear and have 5 tokens or more in A\'s columns and in B\'s: {n_ab}; the second form is commoner with A than with B where beta is above nought, and with B where it is below, in {agree}')
print('   not so: ' + ', '.join(f'{a}/{b} (beta {beta:+.2f}; A {100 * sa:.0f}, B {100 * sb:.0f})' for a, b, beta, sa, sb, ok in lines if not ok))
big = [(a, b, beta, sa, sb) for a, b, beta, sa, sb, ok in lines if ok and abs(sa - sb) >= 0.5]
print(f'   A\'s share and B\'s differ by 20 in 100 or more in {sum(1 for a, b, beta, sa, sb, ok in lines if abs(sa - sb) >= 0.2)}; by less than 20 in: ' + ', '.join(f'{a}/{b}' for a, b, beta, sa, sb, ok in lines if abs(sa - sb) < 0.2))
print(f'   of those, A\'s share and B\'s differ by 50 in 100 or more in {len(big)}: ' + ', '.join(f'{a}/{b} (A {100 * sa:.0f}, B {100 * sb:.0f})' for a, b, beta, sa, sb in big))
