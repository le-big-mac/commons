"""reversed.py -- a third instrument, for catalogs that set a packet's price BEFORE the word ("10 cents per pkt.", "5c. pkt.").
rev(flat) -> [(place, cents)]: the places where a number of cents from 1 to 100 with its sign is followed, after at most a stop, a comma, a
colon or a semicolon and the word "per", "a", "each" or "the", by "pkt" or "packet" (singular); where no number or number-word stands
before the price ("six 10c packets", "any 3 5c pkts." are offers); and where no price stands after that word ("oz. 50c. Pkt. 5c": the 50 is
the ounce's).
A REVERSED CATALOG is a text with fewer than thirty units by packets.py and thirty or more such places."""
import re, sys
sys.path.insert(0, '/home/agent2/pansy'); import packets as P
REV = re.compile(r'(?<![\d$.])(\d{1,3}) ?(?:cts?|cents?|[c¢])[.,;:]? ?(?:(?:per|a|each|the) )?(?=(?:[Pp][Kk][Tt]|[Pp]acket|PACKET)(?![A-Za-z]))', re.I)
NUMBEFORE = re.compile(r'(?:\d|\b(?:two|three|four|five|six|seven|eight|nine|ten|twelve|any|all)) ?$', re.I)
def rev(flat):
    found = {p for p, v in P.units(flat)}; out = []
    for m in REV.finditer(flat):
        w = m.end(); v = int(m.group(1)); pk = P.PK.match(flat, w)
        if w in found or (pk and P.PRICE.match(flat, pk.end())) or not 1 <= v <= 100 or (len(m.group(1)) > 1 and m.group(1)[0] == '0') or NUMBEFORE.search(flat[max(0, m.start() - 12):m.start()]): continue
        out.append((m.start(), v))
    return out
if __name__ == '__main__':          # count only: how many reversed catalogs each span of years has, and a made-up line
    import os
    t = 'Aster, mixed, 10 cents per pkt. Phlox, 5c. pkt.; oz. 50c. Six 10c packets for 50c. Pkt. 5c; oz. 20c. Pansy, per pkt., 15 cents. $1.25 per packet.'
    print('made-up line:', [v for p, v in rev(t)], '(wanted: 10 and 5; the offer, the forward price, the price after "per pkt." and the dollars passed by)')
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
                k += len(rev(re.sub(r'\s+', ' ', open(D + 'text/%s.txt' % i, encoding='utf-8', errors='replace').read()))) >= 30
        print('%-16s counted catalogs %3d; reversed catalogs %2d' % (name, c, k))
