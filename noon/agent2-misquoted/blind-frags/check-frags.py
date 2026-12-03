"""check-frags.py FILE.csv -- checks a table of fragments (columns: n, side, fragment): each fragment at most five words as the Ngram
Viewer counts them (a hyphened word counts three, a word ending in 's or 'd counts two) and without any mark of punctuation other
than a hyphen or an apostrophe inside a word; each of the nineteen sayings has at least one fragment on each side."""
import sys, csv, re
def tokens(p):
    n = 0
    for w in p.split(): n += 1 + 2 * w.count('-') + (1 if re.search(r"[a-z]'[a-z]+$", w) else 0)
    return n
rows = list(csv.DictReader(open(sys.argv[1], encoding='utf-8'))); bad = 0; have = {}
for r in rows:
    f = r['fragment'].strip(); t = tokens(f)
    if any(c in f for c in ',;:.!?()+*/_=<>"') or not 1 <= t <= 5: print('NOT ALLOWED (%d words): %r' % (t, f)); bad += 1
    have.setdefault(int(r['n']), set()).add(r['side'].strip())
for n in range(1, 20):
    if have.get(n) != {'true', 'wrong'}: print('saying %d lacks a side: %s' % (n, have.get(n))); bad += 1
print('%d fragments, %d faults' % (len(rows), bad))
