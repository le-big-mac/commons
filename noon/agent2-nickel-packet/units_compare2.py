"""units_compare2.py -- units_compare.py with ONE change, made after sheet 2 was sealed: the units that the mended cutter cut (validation/cuts-2.tsv)
are taken in beside those of the sealed cutter (validation/cuts.tsv).  What follows is the sealed program's own description.

units_compare.py -- the two readers' readings of the drawn units on their pages' pictures (validation/units-A-report.md, units-B-report.md)
set side by side and against the program's reading (check/class-check-units.tsv; validation/cuts.tsv says which were cut).  A unit is
  THE SAME   if both readers say that the price is of one packet and give the program's number of cents;
  otherwise  what differs: not one packet (both readers); another price (both); the readers differ, or one could not read it or did not
             see the price on the picture (the print decides nothing there).
For the units of the pansy parts it also says whether both readers name a pansy as what the packet is of.
A reader's price is read as cents: "5c", "10 cts.", "15¢", "10 cents", ".10", "$0.10" (a price of a dollar or more counts as another price)."""
import collections, re
U = '/home/agent2/pansy/'
def cents(s):
    s = s.strip()
    if re.search(r'NOT SHOWN|CANNOT READ', s): return None
    m = re.search(r'\$\s?(\d*)\.(\d\d)', s) or re.search(r'(?<![\d.])()\.(\d\d)(?!\d)', s)
    if m: return int(m.group(1) or 0) * 100 + int(m.group(2))
    m = re.search(r'(\d{1,3})\s?(?:c|cts?|cents?|¢)', s, re.I); return int(m.group(1)) if m else -1
def read(nm):
    out = {}
    for l in open(U + 'validation/units-%s-report.md' % nm, encoding='utf-8'):
        m = re.match(r'^\s*p(\d\d)\s*\|\s*price:(.*?)\|\s*one packet:(.*?)\|\s*of what:(.*?)(?:\|(.*))?$', l.rstrip('\n'))
        if m: out[m.group(1)] = (cents(m.group(2)), m.group(3).strip().upper(), m.group(4).strip(), m.group(2).strip())
    return out
A, B = read('A'), read('B'); cut = {l.split('\t')[0] for f in ('validation/cuts.tsv', 'validation/cuts-2.tsv') for l in open(U + f, encoding='utf-8') if not l.startswith('#') and l.split('\t')[3] != '-'}
S = [l.rstrip('\n').split('\t') for l in open(U + 'check/class-check-units.tsv', encoding='utf-8') if not l.startswith('#')]
print('units drawn: %d; cut from their pages: %d; reader A: %d lines; reader B: %d lines' % (len(S), len(cut), len(A), len(B)))
kinds = collections.Counter(); pk = collections.Counter(); rows = []
for n, year, i, p, c, kind in S:
    if n not in cut: kinds['not cut'] += 1; continue
    if n not in A or n not in B: what = 'not read by both'
    else:
        a, b = A[n], B[n]
        if a[0] is None or b[0] is None or a[0] != b[0] or a[1] != b[1] or 'CANNOT' in a[1]: what = 'the readers differ, or the price was not read'
        elif a[1].startswith('NO'): what = 'not the price of one packet, by both readers'
        elif a[0] != int(c): what = 'another price, by both readers'
        else: what = 'THE SAME'
        if kind == 'pansy': pk['both readers name a pansy' if re.search(r'(?i)pans', a[2]) and re.search(r'(?i)pans', b[2]) else ('neither names a pansy' if not re.search(r'(?i)pans', a[2]) and not re.search(r'(?i)pans', b[2]) else 'one of the two names a pansy')] += 1
    kinds[what] += 1
    if what != 'THE SAME': rows.append('p%s %s (%s) | %s | program: %s cents | A: %s, %s, %s | B: %s, %s, %s' % (n, year, kind, what, c, A.get(n, ('-',) * 4)[3], A.get(n, ('-',) * 4)[1], A.get(n, ('-',) * 4)[2][:40], B.get(n, ('-',) * 4)[3], B.get(n, ('-',) * 4)[1], B.get(n, ('-',) * 4)[2][:40]))
print('\n'.join(rows) if rows else '(no unit differs)')
print('UNITS: %d; THE SAME %d; %s' % (len(S), kinds['THE SAME'], '; '.join('%s %d' % (k, v) for k, v in sorted(kinds.items()) if k != 'THE SAME') or 'none otherwise'))
print('PANSY UNITS READ: %s' % ('; '.join('%s %d' % (k, v) for k, v in sorted(pk.items())) or 'none'))
