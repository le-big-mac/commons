"""cut_chunks.py DJVU.txt OUTDIR -- the four series of experiments of the Edinburgh edition (1838), as the Internet Archive's machine read them, cut into
twelve pieces of some twenty experiments each for the readers.  A piece begins at an experiment's heading and ends before the next piece's first
heading; the first line of each piece (added here, in square brackets) names the series and the experiments in it.  Prints what it found."""
import re, sys
L = open(sys.argv[1], encoding='utf-8', errors='replace').read().split('\n'); OUT = sys.argv[2]
SER = [(1, 5374, 5620), (2, 5620, 7214), (3, 7214, 10162), (4, 10162, 11806)]          # the lines of the four series' headings, and of the table that follows them
heads = {}
for s, a, b in SER:
    hs = []
    for i in range(a - 1, b - 1):
        m = re.match(r'(?i)^\s*\S{0,2}xperi[a-z^]*\s+([0-9IlS]{1,3})\s*[.,]?\s*$', L[i])
        if m: hs.append((i, m.group(1)))
    heads[s] = hs; print('series %d: %d headings found: %s' % (s, len(hs), ' '.join(h[1] for h in hs)))
EXPECT = {1: 4, 2: 56, 3: 116, 4: 64}
PIECES = [(1, 1, 4), (2, 1, 16), (2, 17, 36), (2, 37, 56), (3, 1, 20), (3, 21, 40), (3, 41, 60), (3, 61, 80), (3, 81, 100), (3, 101, 116), (4, 1, 22), (4, 23, 44), (4, 45, 64)]
def line_of(s, n):          # the line of the heading of experiment n of series s: by its number where the machine read it, else None
    for i, t in heads[s]:
        if t.replace('IS', '18').replace('l', '1').replace('I', '1').replace('S', '5') == str(n): return i
    return None
NAME = {1: 'FIRST', 2: 'SECOND', 3: 'THIRD', 4: 'FOURTH'}; k = 0; texts = []
for j, (s, a, b) in enumerate(PIECES):
    start = line_of(s, a) if a > 1 else [x for x in SER if x[0] == s][0][1] - 1          # a series' first piece begins at the series' own heading (its introduction has the year)
    if j + 1 < len(PIECES) and PIECES[j + 1][0] == s: end = line_of(s, PIECES[j + 1][1])
    else: end = [x for x in SER if x[0] == s][0][2] - 1
    assert start is not None and end is not None, (s, a, b)
    texts.append((s, a, b, L[start:end]))
# the first series (four experiments) goes with the first piece of the second
out = [(texts[0][0:3], texts[1][0:3], texts[0][3] + ['', ''] + texts[1][3])] + [((t[0], t[1], t[2]), None, t[3]) for t in texts[2:]]
for k, (p, q, body) in enumerate(out):
    label = '[A piece of the book. %s SERIES, experiments %d to %d' % (NAME[p[0]], p[1], p[2]) + ('; then %s SERIES, experiments %d to %d' % (NAME[q[0]], q[1], q[2]) if q else '') + '. Page heads, page numbers and the editor\'s footnotes stand in the text where the pages broke.]'
    open('%s/piece-%02d.txt' % (OUT, k + 1), 'w', encoding='utf-8').write(label + '\n\n' + '\n'.join(body) + '\n')
    print('piece-%02d.txt: %s; %d lines, %d words' % (k + 1, label[22:80], len(body), len(' '.join(body).split())))
