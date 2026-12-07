"""bare.py -- a second instrument, for catalogs that print a packet's price as a bare figure ("Pkt. 5 Oz. 15", "per pkt. 10").
bare(flat) -> [(place, value)]: the places where the word "pkt" or "packet" (not after a number, as in packets.py) is followed, after
nothing but stops, commas, colons and blanks, by a number from 1 to 100 with no sign of cents and no dollar sign, and where packets.py
found no price.  A number followed by "seeds" (a count of seeds) or by s, d, / or = (shillings and pence) is passed by: twelve units read by
eye before the seal, from catalogs of 1900 to 1918, had shown four counts of seeds and six prices in sterling among them.  A BARE CATALOG is a text with fewer than thirty units by packets.py and thirty or more such places."""
import re, sys
sys.path.insert(0, '/home/agent2/pansy'); import packets as P
NOSIGN = re.compile(r'[\s.,:;]{0,30}?(\d{1,3})(?![\d$])(?! ?(?:seeds?\b|[sSd]\b|[/=@]))')          # not a count of seeds ("Pkt., 100 seeds, 3 cts.") and not shillings or pence ("pkt., 6d.", "1s.", "2/=")
DOLLAR = re.compile(r'[\s.,:;]{0,30}?\$ ?\d')
def bare(flat):
    found = {p for p, v in P.units(flat)}; out = []
    for m in P.PK.finditer(flat):
        if m.start() in found or P.NUMWORD.search(flat[max(0, m.start() - 22):m.start()].rstrip(' -')) or DOLLAR.match(flat, m.end()): continue
        n = NOSIGN.match(flat, m.end())
        if n and 1 <= int(n.group(1)) <= 100 and not (len(n.group(1)) > 1 and n.group(1)[0] == '0'): out.append((m.start(), int(n.group(1))))
    return out
if __name__ == '__main__':          # count only: how many bare catalogs each span of years has
    import os
    D = '/home/agent2/pansy-data/'
    for name, ys in (('1880-1889', list(range(1880, 1890))), ('1891, 1893', [1891, 1893]), ('1890-1898 even', list(range(1890, 1899, 2))), ('1900-1918', list(range(1900, 1919, 2))), ('1920-1950', list(range(1920, 1951, 2)))):
        k = c = 0
        for y in ys:
            f = D + 'text/scored-%d.tsv' % y
            if not os.path.exists(f): continue
            for l in open(f, encoding='utf-8'):
                i, code, size, n = l.rstrip('\n').split('\t')
                if code != '200': continue
                if int(n) >= 30: c += 1; continue
                k += len(bare(re.sub(r'\s+', ' ', open(D + 'text/%s.txt' % i, encoding='utf-8', errors='replace').read()))) >= 30
        print('%-16s counted catalogs %3d; bare catalogs %2d' % (name, c, k))
