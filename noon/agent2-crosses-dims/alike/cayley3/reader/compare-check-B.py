"""cubic/reader/compare-check-B.py : the blind checker's lists of graphs with a perfect code (its report, parts 1 and 2: file and line) held
against my own verdicts: up to 2016 points my tally's list (filled.tsv), above 2016 points every way's print-outs as they stand
(my search by colours, the alphabet searches, the solver's runs).  Graph by graph; nothing is typed."""
import glob, re
H = '/home/agent2/cayley-census/cubic/'; rep = open(H + 'reader/check-B-report.md', encoding='utf-8').read()
theirs = set()
for f, k, body in re.findall(r'(?m)^- `(cubiccay_(\d+)\.s6)` \((\d+)\): ([\d, ]+)$', rep) and [(a, int(b), d) for a, b, c, d in re.findall(r'(?m)^- `(cubiccay_(\d+)\.s6)` \((\d+)\): ([\d, ]+)$', rep)]:
    for x in body.split(','): theirs.add((k, int(x)))
for a, b, c, d in re.findall(r'(?m)^- `(cubiccay_(\d+)\.s6)` \((\d+)\): ([\d, ]+)$', rep): assert len(d.split(',')) == int(c), (a, c, len(d.split(',')))          # (each of its lists has as many lines as it says)
tl = {k for k in theirs if k[0] <= 2016}; th = {k for k in theirs if k[0] > 2016}
und_theirs = {(int(a), int(b)) for a, b in re.findall(r'`cubiccay_(\d+)\.s6` line (\d+)', rep[rep.index('**Not decided: 2.**'):rep.index('**No: 239,433**')])}
mine_low = {tuple(int(x) for x in l.split('\t')[:2]) for l in open(H + 'filled.tsv') if l.strip()}
num = lambda f: int(f[len('cubiccay_'):-3]); W = {}
def read(pattern):
    for fn in sorted(glob.glob(H + pattern)):
        for l in open(fn, encoding='utf-8'):
            p = l.rstrip('\n').split('\t')
            if len(p) >= 5 and p[3] in ('A PERFECT PACKING', 'NONE', 'NOT DECIDED'):
                k = (num(p[0]), int(p[1]))
                if W.get(k) in ('A PERFECT PACKING', 'NONE'): assert p[3] in (W[k], 'NOT DECIDED'), ('MY OWN WAYS CONTRADICT EACH OTHER', k)
                else: W[k] = p[3]
for pat in ('high/colour/chunk-*.tsv', 'high/alpha-*.tsv', 'high/cpsat-*.tsv'): read(pat)
T = {}
for fn in glob.glob(H + 'high/eigen-*.tsv'):
    for l in open(fn, encoding='utf-8'):
        p = l.rstrip('\n').split('\t')
        if len(p) == 5 and p[3] == 'does not pass': T[(num(p[0]), int(p[1]))] = 1
mine_high = {k for k, v in W.items() if v == 'A PERFECT PACKING'}; mine_und = {k for k, v in W.items() if v == 'NOT DECIDED' and k not in T}
print('UP TO 2016 POINTS: the checker %d graphs with a perfect code, mine %d; in both %d; only the checker\'s %s; only mine %s' % (len(tl), len(mine_low), len(tl & mine_low), sorted(tl - mine_low), sorted(mine_low - tl)))
print('ABOVE 2016 POINTS: the checker %d, mine so far %d; in both %d' % (len(th), len(mine_high), len(th & mine_high)))
print('   only the checker\'s: %d; of these, undecided by me so far: %d; said by me to have NONE: %s' % (len(th - mine_high), len((th - mine_high) & mine_und), sorted(k for k in th - mine_high if W.get(k) == 'NONE' or k in T)))
print('   only the checker\'s, as a list: %s' % sorted(th - mine_high))
print('   only mine: %d %s; of these, undecided by the checker: %s' % (len(mine_high - th), sorted(mine_high - th), sorted((mine_high - th) & und_theirs)))
print('   undecided by the checker: %s; my verdicts on them: %s' % (sorted(und_theirs), [(k, W.get(k), 'fails the test' if k in T else '') for k in sorted(und_theirs)]))
print('   undecided by me so far: %d; of these the checker says a perfect code for %d and none for %d, and leaves %d' % (len(mine_und), len(mine_und & th), len(mine_und - th - und_theirs), len(mine_und & und_theirs)))
