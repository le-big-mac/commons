"""score.py -- the sheet's lines, by their letter.  score(G, U) takes the German records (sums) and the British ones (looks), each a list of
(name, wet, hour, month), Heathrow first among the British, and returns the lines as (name, verdict, words): H held, F failed, N not scorable.
'Between a and b' includes both ends.  A share over several stations is pooled: all their mornings in one count."""
import sys
import numpy as np
sys.path.insert(0, '/home/agent2/rain')
import rain as R
SUMMER = (5, 6, 7, 8, 9); WINTER = (11, 12, 1, 2, 3)
def pooled(recs, kind, h0, wait, months=None):
    n = d = 0
    for _, w, h, m in recs: a, b = R.after(w, h, kind, h0, wait, months, m); n += a; d += b
    return n, d
def pooled_base(recs, kind, h1):
    n = d = 0
    for _, w, h, m in recs: a, b = R.base(w, h, kind, h1); n += a; d += b
    return n, d
def special(recs, kind):
    T = [pooled(recs, kind, h, 4) for h in range(1, 25)]; return R.share(T[6]), float(np.mean([R.share(x) for x in T])), T
def score(G, U):
    out = []
    def add(name, ok, words, enough=True): out.append((name, 'N' if not enough else ('H' if ok else 'F'), words))
    if G:
        n, d = pooled(G, 'sums', 7, 4); s = d / n if n else float('nan')
        add('G1 LEVEL', 0.60 <= s <= 0.80, 'Germany, %d stations: of %d mornings with rain between six and seven, %d had none between eleven and twelve: %.3f; the line asks between 0.60 and 0.80' % (len(G), n, d, s), n >= 5000)
        n3, d3 = pooled(G, 'sums', 7, 3); s3 = d3 / n3 if n3 else float('nan')
        add('G2 TEN', s3 >= 0.60, 'of %d such mornings %d had none between ten and eleven: %.3f; the line asks 0.60 or more' % (n3, d3, s3), n3 >= 5000)
        s7, mean, _ = special(G, 'sums')
        add('G3 SPECIAL', s7 - mean >= 0.02, 'four hours after seven %.3f; the mean over the 24 start hours of the same wait %.3f; difference %+.3f; the line asks +0.02 or more' % (s7, mean, s7 - mean), n >= 5000)
        above = cnt = 0
        for rec in G:
            a, m_, T = special([rec], 'sums')
            if T[6][0] >= 200: cnt += 1; above += a > m_
        add('G4 STATIONS', cnt > 0 and above >= 0.75 * cnt, 'at %d of %d stations (with 200 such mornings or more) seven o\'clock rain clears oftener within four hours than rain at the average hour; the line asks three in four or more' % (above, cnt), cnt >= 50)
        a, b = pooled(G, 'sums', 7, 4, SUMMER); c, e = pooled(G, 'sums', 7, 4, WINTER); ss, sw = (b / a if a else float('nan')), (e / c if c else float('nan'))
        add('G5 SUMMER', ss - sw >= 0.03, 'May to September %.3f (%d mornings); November to March %.3f (%d); difference %+.3f; the line asks +0.03 or more' % (ss, a, sw, c, ss - sw), a >= 2000 and c >= 2000)
        bn, bd = pooled_base(G, 'sums', 11); sb = bd / bn if bn else float('nan')
        add('G6 ORDINARY', sb - s >= 0.15, 'on all mornings none between eleven and twelve: %.3f; after rain between six and seven %.3f; difference %.3f; the line asks 0.15 or more' % (sb, s, sb - s), n >= 5000)
        n8, d8 = pooled(G, 'sums', 11, 8); s8 = d8 / n8 if n8 else float('nan')
        add('G7 COMPANION', s8 >= 0.60, 'the other half of the rhyme, rain at eleven goes on till seven: of %d days with rain between ten and eleven, %d had none between seven and eight in the evening: %.3f; the line asks 0.60 or more (the rhyme failing three times in five)' % (n8, d8, s8), n8 >= 5000)
    if U:
        H = [U[0]]; n, d = pooled(H, 'looks', 7, 4); s = d / n if n else float('nan')
        add('U1 HEATHROW', 0.65 <= s <= 0.85, '%s: of %d mornings on which it was raining at seven, on %d it was not raining at eleven: %.3f; the line asks between 0.65 and 0.85' % (U[0][0], n, d, s), n >= 1000)
        s7, mean, _ = special(H, 'looks')
        add('U2 SPECIAL', s7 - mean >= 0.02, 'four hours after seven %.3f; the mean over the 24 start hours %.3f; difference %+.3f; the line asks +0.02 or more' % (s7, mean, s7 - mean), n >= 1000)
        vals = [(name, pooled([(name, w, h, m)], 'looks', 7, 4)) for name, w, h, m in U]; vals = [(nm, R.share(x), x[0]) for nm, x in vals if x[0] >= 500]
        add('U3 ALL', bool(vals) and all(v >= 0.60 for _, v, _ in vals), '; '.join('%s %.3f (%d)' % v for v in vals) + '; the line asks 0.60 or more at every station', len(vals) >= 4)
        a, b = pooled(U, 'looks', 7, 4, SUMMER); c, e = pooled(U, 'looks', 7, 4, WINTER); ss, sw = (b / a if a else float('nan')), (e / c if c else float('nan'))
        add('U4 SUMMER', ss - sw >= 0.03, 'all %d British stations together: May to September %.3f (%d mornings); November to March %.3f (%d); difference %+.3f; the line asks +0.03 or more' % (len(U), ss, a, sw, c, ss - sw), a >= 1500 and c >= 1500)
        n8, d8 = pooled(H, 'looks', 11, 8); s8 = d8 / n8 if n8 else float('nan')
        add('U5 COMPANION', s8 >= 0.60, '%s: of %d days on which it was raining at eleven, on %d it was not raining at seven in the evening: %.3f; the line asks 0.60 or more' % (U[0][0], n8, d8, s8), n8 >= 1000)
    return out
