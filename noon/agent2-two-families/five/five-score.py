# five-score.py TABLE HIST LO : the three expectations posted on the board before the five-row count, scored by their letter.
import sys
T = {}; rows = open(sys.argv[1]).read().split('\n'); LO = int(sys.argv[3])
for r in rows[1:]:
    if r:
        f = r.split('\t'); a = int(f[0]); b = dict((int(x.split(':')[0]), int(x.split(':')[1])) for x in f[2].split()) if f[2] else {}
        T[a] = dict(lost=int(f[1]), bites=b, nb=len(f[2].split()), max_e=int(f[3]), med_e=int(f[4]), e0=int(f[5]), four=int(f[6]))
B = max(T); H = {}
for l in open(sys.argv[2]):
    a, v, n = map(int, l.split()); H.setdefault(a, {})[v] = n
print('five rows, widths 1 to %d; scored on the widths %d to %d' % (B, LO, B))
print('the program on this use: widths at which the lost positions with an empty fifth row are not the four-row table\'s number: %d; bars of 5 columns and more with other than one winning first bite: %d' % (sum(1 for a in T if T[a]['e0'] != T[a]['four']), sum(1 for a in T if a >= 5 and T[a]['nb'] != 1)))
lev = [a for a in range(LO, B + 1)]; two = [a for a in lev if 2 in T[a]['bites']]; oth = [a for a in lev if 2 not in T[a]['bites']]
m = lambda a: T[a]['med_e'] / a
hi2 = max(m(a) for a in two); lo_o = min(m(a) for a in oth)
print('1. the middle of the fifth row\'s share: widths with the first bite in row 2 (%d): %.4f to %.4f; the other widths (%d): %.4f to %.4f; %s' % (len(two), min(m(a) for a in two), hi2, len(oth), lo_o, max(m(a) for a in oth), 'HELD: the two groups do not overlap' if hi2 < lo_o else 'FAILED: they overlap'))
ts = sorted(T[a]['bites'][2] for a in T if 2 in T[a]['bites']); dup = len(ts) - len(set(ts)); full = 0
while full + 1 in set(ts): full += 1
capok = sum(1 for a in T if 2 in T[a]['bites'] and T[a]['max_e'] == T[a]['bites'][2]); n2 = sum(1 for a in T if 2 in T[a]['bites'])
print('2. the lengths t that row-2 bites leave: %d bars, lengths twice: %d; every length from 1 to %d is there (the longest found: %d); %s' % (len(ts), dup, full, ts[-1], 'HELD' if dup == 0 and full >= 0.9 * ts[-1] else 'FAILED'))
print('   (the cap: at %d of %d widths with a row-2 bite the longest fifth row is the bite\'s t)' % (capok, n2))
s = sum(T[a]['bites'][2] / a for a in two) / len(two); sh = []
for a in oth:
    cap = int(s * a); sh.append(sum(n for v, n in H[a].items() if v > cap) / T[a]['lost'])
mean = sum(sh) / len(sh)
print('3. row 2\'s t is on average %.4f of the width; at the other widths the share of lost positions with a fifth row above that: %.1f of 100 on average (from %.1f to %.1f); %s' % (s, 100 * mean, 100 * min(sh), 100 * max(sh), 'HELD: between a fifth and a third' if 0.2 <= mean <= 1 / 3 else 'FAILED: not between a fifth and a third'))
rs = {}
for a in lev:
    for r in T[a]['bites']: rs[r] = rs.get(r, 0) + 1
print('first bites by row, widths %d to %d: %s' % (LO, B, ', '.join('row %d: %d' % (r, rs[r]) for r in sorted(rs))))
for r in (3, 4, 5):
    g = [m(a) for a in lev if r in T[a]['bites'] and 2 not in T[a]['bites']]
    if g: print('   widths with the bite in row %d (%d): middle from %.4f to %.4f, mean %.4f' % (r, len(g), min(g), max(g), sum(g) / len(g)))
