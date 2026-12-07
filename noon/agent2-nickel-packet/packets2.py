"""packets2.py -- packets.py MENDED after the checker's report (the sealed pattern is not changed; every sheet's score stands as sealed).
The checker found that some catalogs of 1919 price a packet at seven and a half cents, in two forms that the sealed pattern passes by:
"Pkt., 2 for 15c" and "Pkt. 7½c", where the machine reads the half in a dozen ways ("7%c", "7y2c", "7V2C", "71/2c", "714c", "7 Vic").
units(flat) gives the sealed pattern's units and, where it found none at a place of the word, these as well, each as 7.5 cents:
  "2 for 15" with a sign of cents, after the word;
  a 7, then (after one blank at most) one to four signs that are not blanks, then c, C or e, or the word cents: seven and something
  cents that is not a whole number of cents from 1 to 100 (the sealed pattern has taken those).
A first form of this mending took every "N for M cents" after the word; twenty units read by eye showed that outside 1919 those are
offers that follow the single price ("15 cts. per pkt.; 4 for 50 cts."), six of the twenty, and it was narrowed to "2 for 15".
Nothing else is changed: the same word, the same test for a number before it, the same reach."""
import re, sys
sys.path.insert(0, '/home/agent2/pansy'); import packets as P
NFOR = re.compile(r'[\s.,:;]{0,30}?2 for 15 ?(?:cts?|ets?|cents?|[c¢]e?|e)(?![A-Za-z])', re.I)
HALF = re.compile(r'[\s.,:;]{0,30}?7 ?(?:[^\s\d][^\s]{0,3}|\d[^\s]{1,3}) ?(?:cents?|cts?|[cCe])(?![A-Za-z])')
def units(flat):
    out = P.units(flat); found = {p for p, v in out}
    for m in P.PK.finditer(flat):
        if m.start() in found or P.NUMWORD.search(flat[max(0, m.start() - 22):m.start()].rstrip(' -')): continue
        n = NFOR.match(flat, m.end())
        if n: out.append((m.start(), 7.5)); continue
        if HALF.match(flat, m.end()): out.append((m.start(), 7.5))
    return sorted(out)
