"""forms_look.py -- two faults that the class check found in the sealed pattern, counted in every counted catalog (a look made after the score).
(1) A PRICE SET BEFORE ITS WORD ("5c pkt., 30c oz.", "10 cents per packet; 20 cents per ounce"): the sealed pattern takes the next price,
which is the ounce's.  Counted here: places where a price in cents stands directly before the word (with "per", "a", "each" or nothing
between), and how many of the catalog's units begin at such a place.
(2) TRADE PACKETS ("Tr. pkt.", "trade pkt."): a larger packet sold to florists.  Counted: units whose word is preceded by "tr." or "trade".
For each year: the catalogs in which a third or more of the units are of kind (1), and of kind (2); then the year's count of catalogs by
their commonest price with those units left out (a catalog left with fewer than thirty units does not count), beside the sealed count."""
import collections, os, re, statistics as st, sys
sys.path.insert(0, '/home/agent2/pansy'); import packets as P
D = '/home/agent2/pansy-data/'; BEFORE = re.compile(r'(\d{1,3}) ?(?:cts?|cents?|[c¢])\.?,? ?(?:per |a |each |the )?$', re.I); TRADE = re.compile(r'(?:\btr\.?|\btrade) ?$', re.I)
print('year  counted | catalogs with a third or more of their units after a price-before-word: n | of trade packets: n | commonest price sealed: 5c 10c+ | with those units left out: counted 5c 10c+ | middle share at 5c: sealed, mended')
tot = collections.Counter()
for y in range(1890, 1951, 2):
    cats = []
    for l in open(D + 'text/scored-%d.tsv' % y, encoding='utf-8'):
        i, code, size, n = l.rstrip('\n').split('\t')
        if code != '200' or int(n) < 30 or len(cats) >= 10: continue
        flat = re.sub(r'\s+', ' ', open(D + 'text/%s.txt' % i, encoding='utf-8', errors='replace').read()); us = P.units(flat)
        rev = [(p, v) for p, v in us if BEFORE.search(flat[max(0, p - 24):p])]; tr = [(p, v) for p, v in us if TRADE.search(flat[max(0, p - 8):p])]; bad = set(rev) | set(tr); keep = [u for u in us if u not in bad]
        def mode(u): c = collections.Counter(v for p, v in u); top = max(c.values()); return min(v for v in c if c[v] == top)
        cats.append(dict(n=len(us), rev=len(rev), tr=len(tr), mode=mode(us), keep=len(keep), mode2=mode(keep) if len(keep) >= 30 else None, s5=sum(v == 5 for p, v in us) / len(us), s5b=(sum(v == 5 for p, v in keep) / len(keep)) if len(keep) >= 30 else None))
        tot['units'] += len(us); tot['rev'] += len(rev); tot['tr'] += len(tr)
    k2 = [c for c in cats if c['mode2'] is not None]
    print('%d  %7d | %2d | %2d | %2d %2d | %2d %2d %2d | %3.0f %3.0f' % (y, len(cats), sum(3 * c['rev'] >= c['n'] for c in cats), sum(3 * c['tr'] >= c['n'] for c in cats), sum(c['mode'] == 5 for c in cats), sum(c['mode'] >= 10 for c in cats), len(k2), sum(c['mode2'] == 5 for c in k2), sum(c['mode2'] >= 10 for c in k2), 100 * st.median(c['s5'] for c in cats), 100 * st.median(c['s5b'] for c in k2) if k2 else float('nan')))
print('IN ALL: %d units in the counted catalogs; %d begin after a price set before the word (%.1f in 100); %d are trade packets (%.1f in 100)' % (tot['units'], tot['rev'], 100 * tot['rev'] / tot['units'], tot['tr'], 100 * tot['tr'] / tot['units']))
