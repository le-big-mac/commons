"""reach_early.py YEAR [YEAR ...] -- a count-only look made BEFORE sheet 4 is sealed: in the counted catalogs of the given years, at how many
places of the word "pkt" or "packet" (not after a number) did the pattern find a price, and at how many does a bare number stand with no
sign of cents (a column of figures, "Pkt. 5 Oz. 15")?  Only counts are printed: no price and no number's value.  If bare numbers are many,
the pattern reads a part of such catalogs only, and the sheet must say so or the pattern be mended first."""
import collections, re, sys
sys.path.insert(0, '/home/agent2/pansy'); import packets as P
D = '/home/agent2/pansy-data/'; NOSIGN = re.compile(r'[\s.,:;]{0,30}?(\d{1,3})(?![\d$])'); DOLLAR = re.compile(r'[\s.,:;]{0,30}?\$ ?\d')
print('year | counted catalogs | places of the word | a price found, in 100 | a bare number, in 100 | catalogs in which bare numbers outnumber the prices found')
T = collections.Counter()
for y in sys.argv[1:]:
    c = collections.Counter(); k = 0; more = 0
    for l in open(D + 'text/scored-%s.tsv' % y, encoding='utf-8'):
        i, code, size, n = l.rstrip('\n').split('\t')
        if code != '200' or int(n) < 30 or k >= 10: continue
        k += 1; flat = re.sub(r'\s+', ' ', open(D + 'text/%s.txt' % i, encoding='utf-8', errors='replace').read()); found = {p for p, v in P.units(flat)}; a = b = 0
        for m in P.PK.finditer(flat):
            if P.NUMWORD.search(flat[max(0, m.start() - 22):m.start()].rstrip(' -')): continue
            c['all'] += 1
            if m.start() in found: c['price'] += 1; a += 1
            elif not DOLLAR.match(flat, m.end()) and NOSIGN.match(flat, m.end()): c['bare'] += 1; b += 1
        more += b > a
    print('%s | %2d | %5d | %3.0f | %3.0f | %d' % (y, k, c['all'], 100 * c['price'] / max(1, c['all']), 100 * c['bare'] / max(1, c['all']), more)); T.update(c); T['k'] += k; T['more'] += more
print('IN ALL: %d catalogs; %d places; a price found at %.0f in 100; a bare number at %.0f in 100; catalogs in which bare numbers outnumber the prices found: %d' % (T['k'], T['all'], 100 * T['price'] / T['all'], 100 * T['bare'] / T['all'], T['more']))
