"""looks3.py -- the checker's "one thing", run the same hour (not sealed; I had seen everything).  The opening that a Factbook figure
"answers to" takes up every difference between that figure and this shoreline, by construction: the ruler, but also what the figure takes
in (islands or not).  So:
LOOK 9:  each country's LARGEST PIECE alone (its mainland shore, or its largest island) walked at the twenty-one openings, and the Factbook's
         implied openings read again against that; the spread both ways, over all the set and over the countries whose largest piece has
         six tenths or more of their raw shore.
LOOK 10: the Factbook entries whose own words set mainland and islands apart (Croatia, Eritrea, Norway) or leave islands out (Vietnam, Malta):
         each part against its own part of this shoreline.
LOOK 11: a yardstick for the disorder: how far the orders at two openings are from each other.
LOOK 12: lengths instead of openings: at each opening, how widely the Factbook's figure over this shoreline's length scatters over the set;
         the opening that fits the list best, with every island in and with largest pieces alone; the WRI against raw as a yardstick.
LOOK 13: the three pairs with the mainland alone: Chile's mainland shore against all of Italy; the largest piece of the United States
         against all of the Philippines; mainland Australia against all of Japan."""
import json, math, sys
import numpy as np
sys.path.insert(0, '/home/agent2/coast'); import dividers as D, gshhg, measure as M
U = '/home/agent2/coast/'; MJ = json.load(open(U + 'measure.json')); Lst = json.load(open(U + 'lists.json'))['countries']; R = MJ['rulers']; C = MJ['countries']; lr = [math.log(r) for r in R]
pd = json.load(open(U + 'page-data.json')); name = {c['code']: c['name'] for c in pd['countries']}; S = sorted(name)          # (the page's data for the set and its names only)
fb = {c: float(Lst[c]['factbook']) for c in S}; fb['FRA'] = 3427.0; wri = {c: float(Lst[c]['wri']) for c in S}          # the lists' own figures, unrounded; France as in looks1.py
L = np.load('/home/agent2/coast-data/labels-full.npz'); units = [str(x) for x in L['units']]; adm = [str(x) for x in L['adm']]; ent = M.entities(units, adm); codes = sorted(set(ent))
polys = gshhg.read('/home/agent2/coast-data/gshhg/bin/gshhs_f.b', levels=(1,)); PC, nobody = M.pieces(polys, L['unit'], ent, codes); del polys
rawp = lambda x: D.raw_length(np.concatenate([x[1], x[1][:1]])) if x[0] else D.raw_length(x[1])
big = {c: max(PC[c], key=rawp) for c in S}; LB = {c: [M.length_of([big[c]], r) for r in R] for c in S}; RB = {c: rawp(big[c]) for c in S}
def implied(Lv, F):
    if F > Lv[0]: return 'finer'
    if F < Lv[-1]: return 'coarser'
    for k in range(len(Lv) - 1):
        if Lv[k] >= F >= Lv[k + 1]:
            if Lv[k] == Lv[k + 1] or Lv[k + 1] <= 0: return R[k]
            t = (math.log(Lv[k]) - math.log(F)) / (math.log(Lv[k]) - math.log(Lv[k + 1])); return math.exp(lr[k] + t * (lr[k + 1] - lr[k]))
    return 'coarser'
def quart(v, q):
    v = sorted(v); x = q * (len(v) - 1); i = int(math.floor(x)); f = x - i; return v[i] if i + 1 >= len(v) else v[i] + f * (v[i + 1] - v[i])
say = lambda v: v if isinstance(v, str) else '%.1f km' % v
def spread(imp, who):
    ins = [imp[c] for c in who if not isinstance(imp[c], str)]
    return '%d countries: finer %d, coarser %d, inside %d: a tenth of the way up %.2f km, a quarter %.2f, the middle %.2f, three quarters %.2f, nine tenths %.2f (three quarters over a quarter: %.1f times)' % (
        len(who), sum(1 for c in who if imp[c] == 'finer'), sum(1 for c in who if imp[c] == 'coarser'), len(ins), quart(ins, 0.1), quart(ins, 0.25), quart(ins, 0.5), quart(ins, 0.75), quart(ins, 0.9), quart(ins, 0.75) / quart(ins, 0.25))
impA = {c: implied(C[c]['L'], fb[c]) for c in S}; impB = {c: implied(LB[c], fb[c]) for c in S}; main = [c for c in S if RB[c] >= 0.6 * C[c]['raw']]
print('LOOK 9. The Factbook\'s implied openings, with every island in and against the largest piece alone.')
print('  every island in, all the set:        ' + spread(impA, S)); print('  the largest piece alone, all the set: ' + spread(impB, S))
print('  every island in, the %d countries whose largest piece has six tenths or more of their raw shore: ' % len(main) + spread(impA, main)); print('  the largest piece alone, the same countries: ' + spread(impB, main))
print('  some countries, every island in | the largest piece alone (its share of the raw shore):')
for c in ('CAN', 'USA', 'RUS', 'IDN', 'CHL', 'AUS', 'NOR', 'BRA', 'PHL', 'FIN', 'CHN', 'JPN', 'SWE', 'MEX', 'GBR', 'IND', 'GRC', 'ITA', 'FRA', 'ESP', 'DEU', 'IRL', 'DNK', 'HRV', 'VNM', 'EGY', 'TUR', 'NZL'):
    print('    %-16s Factbook %7.0f km: %-10s | %-10s (%.0f in 100)' % (name[c][:16], fb[c], say(impA[c]), say(impB[c]), 100 * RB[c] / C[c]['raw']))
print()
print('LOOK 10. Entries of the Factbook whose own words say what they take in.')
def rest(c): return [max(C[c]['L'][k] - LB[c][k], 0.0) for k in range(len(R))]
for c, parts in (('HRV', (('mainland', 1777.0, 'B'), ('islands', 4058.0, 'I'), ('both', 5835.0, 'A'))), ('ERI', (('mainland on the Red Sea', 1151.0, 'B'), ('islands in the Red Sea', 1083.0, 'I'), ('both', 2234.0, 'A'))),
                 ('NOR', (('"the mainland"', 2650.0, 'B'), ('the entry\'s first figure (mainland, "long fjords, numerous small islands, and minor indentations")', 25148.0, 'B'), ('the same against every island in', 25148.0, 'A'), ('"island coastlines"', 58133.0, 'I'), ('all three figures together', 83281.0, 'A'))),
                 ('VNM', (('"excludes islands"', 3444.0, 'B'), ('the same against every island in', 3444.0, 'A'))), ('MLT', (('"excludes 56 km for the island of Gozo"', 196.8, 'B'), ('with Gozo\'s 56 km', 252.8, 'A')))):
    print('  %s (raw: largest piece %.0f km, the rest %.0f km):' % (name[c], RB[c], C[c]['raw'] - RB[c]))
    for what, F, v in parts:
        Lv = LB[c] if v == 'B' else rest(c) if v == 'I' else C[c]['L']; print('    %-100s %7.1f km against %-22s: %s' % (what, F, {'B': 'the largest piece', 'I': 'all but the largest piece', 'A': 'every piece'}[v], say(implied(Lv, F))))
print()
def dis(a, b, who):
    n = len(who); d = 0
    for i in range(n):
        for j in range(i + 1, n): d += 1 if (a[who[i]] - a[who[j]]) * (b[who[i]] - b[who[j]]) < 0 else 0
    return 200.0 * d / (n * (n - 1))
at = lambda k: {c: C[c]['L'][k] for c in S}; long64 = sorted(S, key=lambda c: -C[c]['raw'])[:64]
print('LOOK 11. A yardstick: pairs of the set, in 100, on which the orders at two openings disagree.')
print('  0.5 km against:  ' + '  '.join('%.1f km: %.1f' % (R[k], dis(at(0), at(k), S)) for k in (2, 4, 6, 8, 10, 13, 16, 20)))
print('  8 km against:    ' + '  '.join('%.1f km: %.1f' % (R[k], dis(at(8), at(k), S)) for k in (0, 4, 6, 10, 13, 16, 20)))
print('  the Factbook against each opening, the least: %.1f (at %.1f km); so the Factbook\'s order is as far from the nearest opening\'s order as the order at 0.5 km is from the order at about %s km' % (min(dis(fb, at(k), S) for k in range(21)), R[min(range(21), key=lambda k: dis(fb, at(k), S))], next(('%.0f' % R[k] for k in range(21) if dis(at(0), at(k), S) >= min(dis(fb, at(j), S) for j in range(21))), 'more than 512')))
print('  among the 64 longest shores (2,016 pairs): the Factbook against each opening: least %.1f (at %.1f km), most %.1f; the WRI against 0.5 km: %.1f; 0.5 km against 45.3 km: %.1f' % (min(dis(fb, at(k), long64) for k in range(21)), R[min(range(21), key=lambda k: dis(fb, at(k), long64))], max(dis(fb, at(k), long64) for k in range(21)), dis(wri, at(0), long64), dis(at(0), at(13), long64)))
print()
print('LOOK 12. Lengths instead of openings: the Factbook\'s figure over this shoreline\'s length at one opening, over the set.')
def scat(num_, den, who):
    q = sorted(num_[c] / den[c] for c in who if den[c] > 0); return quart(q, 0.1), quart(q, 0.25), quart(q, 0.5), quart(q, 0.75), quart(q, 0.9), sum(1 for x in q if 1 / 1.5 <= x / quart(q, 0.5) <= 1.5), len(q)
print('  opening   a tenth  a quarter  middle  three quarters  nine tenths | nine tenths over a tenth | within a factor 1.5 of the middle')
bestk = None
for k in range(21):
    s = scat(fb, at(k), S); w = s[4] / s[0]
    if bestk is None or w < bestk[1]: bestk = (k, w)
    if k % 2 == 0: print('  %6.1f km  %6.2f  %6.2f  %6.2f  %6.2f  %6.2f | %5.1f times | %d of %d' % (R[k], s[0], s[1], s[2], s[3], s[4], w, s[5], s[6]))
s = scat(fb, at(bestk[0]), S); print('  the opening at which the Factbook\'s figures scatter least: %.1f km: nine tenths over a tenth %.1f times; three quarters over a quarter %.2f times' % (R[bestk[0]], bestk[1], s[3] / s[1]))
bestb = min(range(21), key=lambda k: (lambda s: s[4] / s[0])(scat(fb, {c: LB[c][k] for c in main}, main))); sb = scat(fb, {c: LB[c][bestb] for c in main}, main); sa = scat(fb, at(bestk[0]), main)
print('  the %d countries whose largest piece has six tenths of their shore: every island in, at %.1f km: nine tenths over a tenth %.1f times; the largest piece alone, at its best opening (%.1f km): %.1f times' % (len(main), R[bestk[0]], sa[4] / sa[0], R[bestb], sb[4] / sb[0]))
s = scat(wri, {c: C[c]['raw'] for c in S}, S); print('  the yardstick: the WRI\'s figure over raw: a tenth %.3f, nine tenths %.3f: %.2f times; within a factor 1.5 of the middle: %d of %d' % (s[0], s[4], s[4] / s[0], s[5], s[6]))
print()
print('LOOK 13. The three pairs with the mainland alone on the longer side.')
for a, b, what in (('CHL', 'ITA', 'Chile\'s mainland shore alone against all of Italy'), ('USA', 'PHL', 'the largest piece of the United States alone against all of the Philippines'), ('AUS', 'JPN', 'mainland Australia alone against all of Japan')):
    win = [k for k in range(21) if LB[a][k] > C[b]['L'][k]]; print('  %s: the longer at %d of 21 openings%s; at 0.5 km %.0f against %.0f, at 45.3 km %.0f against %.0f, at 512 km %.0f against %.0f; the Factbook: %.0f and %.0f' % (
        what, len(win), '' if len(win) == 21 else ' (not at ' + ', '.join('%.1f' % R[k] for k in range(21) if k not in win) + ' km)', LB[a][0], C[b]['L'][0], LB[a][13], C[b]['L'][13], LB[a][20], C[b]['L'][20], fb[a], fb[b]))
