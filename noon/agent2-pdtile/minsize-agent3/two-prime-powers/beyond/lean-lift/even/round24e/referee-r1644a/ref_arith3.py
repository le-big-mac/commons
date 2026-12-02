# A by-product (Statements 8 and 9 are the other referee's): the table of Theorem R1644 (ii) formed again from the
# text's rules, with my own formulas for F, K, nb, t and the clause of Lemma III16 (b).
from itertools import product
import rformulas as rf
E = 382096; TARGET = 501954
V4 = [v for v in product(range(5), repeat=5) if sum(v) == 4]
H20 = {(4,4,4,4,4), (6,4,4,4,2), (6,6,4,2,2), (8,4,4,2,2), (8,6,2,2,2)}
TEXT = {(6,6,4,4,4):(4610,6156,499316),(8,4,4,4,4):(8706,5292,501074),(10,4,4,4,2):(4738,6156,498188),(6,6,6,4,2):(4354,6732,497540),(8,6,4,4,2):(8194,8316,499484),(12,4,4,2,2):(4498,7020,497804),(10,6,4,2,2):(5282,9036,499484),(14,4,2,2,2):(5378,7740,497588),(8,6,6,2,2):(7714,8652,498140),(8,8,4,2,2):(7682,9900,499276),(12,6,2,2,2):(5486,11436,500764),(16,2,2,2,2):(5594,8556,497772),(10,8,2,2,2):(8642,10284,499212)}
def clause(c):
    return 0 in c and sum(1 for x in c if x > 4) <= 2 and max(c) <= 6
top = []; top_nob = []
for s in rf.N24:
    bh = 0; nh = 0; best = (0, None); best_nob = 0; other884 = 0
    for y in V4:
        for z in V4:
            if any(y[t] + z[t] > s[t] for t in range(5)): continue
            a = tuple(s[t] - z[t] for t in range(5)); a2 = tuple(s[t] - y[t] for t in range(5))
            c = tuple(s[t] - y[t] - z[t] for t in range(5))
            ey, ez = rf.even_proper(s, y), rf.even_proper(s, z)
            if ey and ez:
                sa = tuple(sorted(a, reverse=True)); sa2 = tuple(sorted(a2, reverse=True))
                e = 512 if (sa in H20 or sa2 in H20) else 768
                two = 0 if (sa == (4,4,4,4,4) and sa2 == (4,4,4,4,4)) else 2
                sb = rf.F(s, y, z) + e + 6 * rf.t_of(a) + 6 * rf.t_of(a2) + two
                bh = max(bh, sb)
            else:
                cands = []
                if not ez: cands.append(6 * rf.nb(a))
                if not ey: cands.append(6 * rf.nb(a2))
                sb = min(cands); nh = max(nh, sb)
            iii = 36 * 2208 if clause(c) else 36 * 2226
            tot = E + iii + sb + rf.N24[s]
            assert tot <= TARGET
            best = max(best, (tot, (y, z)))
            best_nob = max(best_nob, E + 36 * 2226 + sb + rf.N24[s])
            if s == (8,4,4,4,4) and (y, z) != ((4,0,0,0,0), (4,0,0,0,0)): other884 = max(other884, tot)
    ok = (bh, nh, best[0]) == TEXT[s]
    print(s, ': Lemma S largest with both unions heavy', bh, '; with one not heavy', nh, '; largest sum', best[0], 'at', best[1], '(%d below)' % (TARGET - best[0]), '; without (b):', best_nob, '' if ok else '  DIFFERS FROM THE TEXT %s' % (TEXT[s],))
    top.append(best[0]); top_nob.append(best_nob)
    if s == (8,4,4,4,4): print('    (8,4,4,4,4): largest sum of a placement other than the main one:', other884)
print('largest of all:', max(top), '; second:', sorted(top)[-2], '; without Lemma III16 (b):', max(top_nob), '(%d below)' % (TARGET - max(top_nob)))
