"""packets.py TEXTFILE [show] -- the prices of PACKETS in the machine-read text of a seed catalog.

A UNIT is a place where the word "pkt" or "packet" (singular, not after a number: "3 pkts. for 25c" and "six 10c packets" are offers, not
prices) is followed, after nothing but stops, commas, colons and blanks, by a number of cents with its sign: "Pkt. 5c", "pkt., 10 cts.",
"Packet, 5 cts.", "Pkt...15¢", "Pkt. 10e", "pkt., 10 ets.", "Pkt. 10ce" (the machine often reads c as e), "Pkt. I5c" (I or l for 1, O for 0,
only inside such a price); up to thirty stops and blanks may lead to the price (dotted leaders).
A price from 1 to 100 cents is kept.  A packet named with no price after it (a column's head "Pkt. Oz."), a price with no sign of cents
("Pkt. 5 Oz."), and a price in dollars are passed by: the count is of what the pattern finds, not of every packet in the catalog.

The PANSY packets of a catalog are the units that stand in its pansy part: from the first place where PANSY or PANSIES stands in capitals
(a heading) to the last mention of the word, in any letters, that follows within 6,000 characters of the one before it, and on to the next
unit after that mention.  A catalog with no such heading has none.

Functions: units(flat) -> [(place, cents)]; pansy(flat, us) -> [(place, cents)]; summary(us) -> n, share at 5, share at 10, the commonest."""
import collections, re, sys
PK = re.compile(r'(?<![A-Za-z])(?:[Pp][Kk][Tt]|[Pp]acket|PACKET)(?![A-Za-z])')
PRICE = re.compile(r'[\s.,:;]{0,30}?([0-9IlO]{1,3}) ?(?:cts?|ets?|cents?|[c¢]e?|e)(?![A-Za-z])', re.I)
NUMWORD = re.compile(r'(?:\d|\b(?:two|three|four|five|six|seven|eight|nine|ten|twelve|any|all)) ?(?:\d{1,2} ?(?:cts?|cents?|[c¢])\.? ?)?$', re.I)
def units(flat):
    out = []
    for m in PK.finditer(flat):
        if NUMWORD.search(flat[max(0, m.start() - 22):m.start()].rstrip(' -')): continue          # "3 pkts", "Six 10c packets", "any six five-cent packets"
        p = PRICE.match(flat, m.end())
        if not p: continue
        raw = p.group(1)
        if not re.search(r'\d', raw): continue
        s = raw.replace('I', '1').replace('l', '1').replace('O', '0')
        if not s.isdigit(): continue
        v = int(s)
        if 1 <= v <= 100 and not (len(s) > 1 and s[0] == '0'): out.append((m.start(), v))
    return out
HEAD = re.compile(r'(?<![A-Za-z])PANS(?:Y|IES)(?![A-Za-z])'); WORD = re.compile(r'(?i)(?<![A-Za-z])pans(?:y|ies)(?![A-Za-z])')
def pansy(flat, us):
    h = HEAD.search(flat)
    if not h: return []
    end = h.end()
    for m in WORD.finditer(flat, h.end()):
        if m.start() - end > 6000: break
        end = m.end()
    nxt = next((p for p, v in us if p > end), end); return [(p, v) for p, v in us if h.start() <= p <= nxt]
def summary(us):
    n = len(us); c = collections.Counter(v for p, v in us)
    return n, (c[5] / n if n else 0), (c[10] / n if n else 0), (c.most_common(1)[0][0] if n else None)
if __name__ == '__main__':
    flat = re.sub(r'\s+', ' ', open(sys.argv[1], encoding='utf-8', errors='replace').read()); us = units(flat); ps = pansy(flat, us); n, s5, s10, mode = summary(us)
    print('%s: %d units; at 5 cents %.0f in 100, at 10 cents %.0f; the commonest %s; pansy packets %d%s' % (sys.argv[1].split('/')[-1], n, 100 * s5, 100 * s10, mode, len(ps), (': ' + ' '.join(str(v) for p, v in ps)) if ps else ''))
    if len(sys.argv) > 2:
        c = collections.Counter(v for p, v in us); print('   prices: ' + ', '.join('%dc x%d' % kv for kv in sorted(c.items())))
        for p, v in ps[:40]: print('   pansy %3dc | %s' % (v, flat[max(0, p - 70):p + 22]))
