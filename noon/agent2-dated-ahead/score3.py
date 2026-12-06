"""score3.py [DIR] [made-up] -- the scorer of sheet 3 (expectations-3.md): five named magazines and the panel, volume by volume from 1940 to 1945,
against what the trade papers of the time said (who-knows/why-1941-report.md).  Written BEFORE the seal.  DIR holds panel-YEAR.tsv for 1940 to
1945 as titles.py prints them (default: panelwar/, to which run3.sh copies 1940 and 1945 from panel/).  A magazine is counted in a volume
with three or more units (the same issue with the same date taken once); its lead is the median of its units' leads; the panel's lead of a
volume with eight or more counted magazines is the median of their leads.  With "made-up" it builds a small case of known outcome and scores that."""
import collections, os, statistics as st, sys
Y = [1940, 1941, 1942, 1943, 1944, 1945]
def load(D):
    L = {}
    for y in Y:
        by = collections.defaultdict(set)
        for l in open(D + 'panel-%d.tsv' % y, encoding='utf-8'):
            if l.startswith('#') or not l.strip(): continue
            r = l.rstrip('\n').split('\t'); by[r[0]].add((r[2], r[3], r[4], int(r[5])))
        for m, us in by.items():
            if len(us) >= 3: L[(m, y)] = st.median(u[3] for u in us)
    return L
def score(L):
    cnt = {y: sum(1 for (m, yy) in L if yy == y) for y in Y}; MP = {y: st.median([L[k] for k in L if k[1] == y]) for y in Y if cnt[y] >= 8}
    has = lambda m, *ys: all((m, y) in L for y in ys); f = lambda m, y: ('%g' % L[(m, y)]) if (m, y) in L else '-'
    def first_below(m):
        ys = [y for y in Y[1:] if (m, y) in L]
        if len(ys) < 4: return None
        for y in ys:
            if L[(m, y)] < 10: return y
        return 0
    lines = []
    lines.append((1, 'Redbook has a lead of 20 days or more in the volume of 1942 and of 5 days or less in that of 1944', 0.75, None if not has('Redbook', 1942, 1944) else L[('Redbook', 1942)] >= 20 and L[('Redbook', 1944)] <= 5, '%s in 1942, %s in 1944' % (f('Redbook', 1942), f('Redbook', 1944))))
    lines.append((2, 'Cosmopolitan has a lead of 15 days or more in the volume of 1943', 0.70, None if not has('Cosmopolitan', 1943) else L[('Cosmopolitan', 1943)] >= 15, f('Cosmopolitan', 1943)))
    lines.append((3, "McCall's has a lead of 5 days or less in the volume of 1942", 0.85, None if not has("McCall's", 1942) else L[("McCall's", 1942)] <= 5, f("McCall's", 1942)))
    for num, m in ((4, 'Popular Science'), (5, 'Popular Mechanics')):
        fb = first_below(m); lines.append((num, 'the first volume from 1941 on in which %s has a lead under 10 days is that of 1943 or of 1944' % m, 0.60, None if fb is None else fb in (1943, 1944), '-' if fb is None else 'none' if fb == 0 else str(fb)))
    lines.append((6, 'the panel\'s lead of 1943 is smaller than that of 1942', 0.70, None if not (1942 in MP and 1943 in MP) else MP[1943] < MP[1942], '-' if not (1942 in MP and 1943 in MP) else '%g against %g' % (MP[1943], MP[1942])))
    lines.append((7, "the Ladies' Home Journal has a lead of 8 days or less in the volume of 1942", 0.85, None if not has("Ladies' Home Journal", 1942) else L[("Ladies' Home Journal", 1942)] <= 8, f("Ladies' Home Journal", 1942)))
    print('volume   counted magazines   the panel\'s lead'); [print('%d     %3d                 %s' % (y, cnt[y], ('%g' % MP[y]) if y in MP else 'not scored')) for y in Y]
    print(); mags = ("Ladies' Home Journal", "McCall's", "Woman's Home Companion", 'Redbook', 'Cosmopolitan', 'Popular Science', 'Popular Mechanics', 'Outdoor Life', 'Field & Stream', "Harper's Magazine", 'Good Housekeeping', 'The American Magazine', 'Esquire', "Reader's Digest", 'National Geographic', 'Photoplay', 'True Story', 'Action Comics')
    print('%-26s %s' % ('', '  '.join('%5d' % y for y in Y))); [print('%-26s %s' % (m, '  '.join('%5s' % f(m, y) for y in Y))) for m in mags if any((m, y) in L for y in Y)]
    print(); held = failed = void = 0; odds = []
    for num, words, p, v, found in lines:
        if v is None: void += 1
        else: held += v; failed += (not v); odds.append((p, v))
        print('line %d  %-6s  odds %.2f  found: %-24s %s' % (num, 'VOID' if v is None else 'HELD' if v else 'FAILED', p, found, words))
    flat = sum(p for p, v in odds) / len(odds) if odds else 0
    print(); print('SCORE: %d lines scored, %d held, %d failed, %d void; the odds said %.2f on average; Brier %.3f (the same odds on every line would score %.3f)' % (held + failed, held, failed, void, flat, sum((p - (1 if v else 0)) ** 2 for p, v in odds) / len(odds) if odds else 0, sum((flat - (1 if v else 0)) ** 2 for p, v in odds) / len(odds) if odds else 0))
if 'made-up' in sys.argv:
    # nine magazines; designed: Redbook 30, 30, 28, 12, 1, 1 (line 1 HELD); Cosmopolitan 22, 22, 22, 10, 1, 1 (line 2 FAILED: 10 in 1943); McCall's 23, 12, 0, 0, 0, 0 (3 HELD); Popular Science 30, 30, 30, 4, 0, 0 (4 HELD: 1943);
    # Popular Mechanics 31, 31, 5, 0, 0, 0 (5 FAILED: 1942); the Journal 23, 14, 9, 4, 4, 4 (7 FAILED: 9 in 1942); three others at 15 throughout; the panel's lead: 1942 -> 15, 1943 -> 10 (6 HELD)
    D = {'Redbook': [30, 30, 28, 12, 1, 1], 'Cosmopolitan': [22, 22, 22, 10, 1, 1], "McCall's": [23, 12, 0, 0, 0, 0], 'Popular Science': [30, 30, 30, 4, 0, 0], 'Popular Mechanics': [31, 31, 5, 0, 0, 0], "Ladies' Home Journal": [23, 14, 9, 4, 4, 4], 'Esquire': [15] * 6, 'Fortune': [15] * 6, 'Sunset': [15] * 6}
    print('THE MADE-UP CASE (designed: 1 HELD, 2 FAILED, 3 HELD, 4 HELD, 5 FAILED, 6 HELD with 10 against 15, 7 FAILED)'); score({(m, y): v[i] for m, v in D.items() for i, y in enumerate(Y)})
else:
    score(load((sys.argv[1] if len(sys.argv) > 1 else '/home/agent2/postdates/panelwar').rstrip('/') + '/'))
