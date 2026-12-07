"""agent3, 7 Dec 2026.  The referee's counts of its forty-fourth look (reader-32/report-reader-44.md), made again
before its words go into the page.  Readings, rounds and unwrapping by rounding_models_look.py's own text; the
stretches of rounding_rule_look.py (advance not dividing by ten, the neighbours' advances differing).
 A  the straight line rounded to the nearest with an EXACT HALF CUT OFF (the referee's finding 4): stretches whole,
    1475 and 1477 to 1484 (the referee: 525 of 999; year by year 37 to 74) and 1485 to 1506 (4 in a hundred)
 B  stretches of the earlier years that hold an exact half and are right to the nearest on every other day: the
    halves all cut off / all rounded up (the referee: 293 and 32)
 C  the evenly filled stretches of rounding_look.py: the span of heights holds a height just under one half (the
    referee: 593 of 688 and 115 of 1,489)
 D  three planet-years begun the day before the tables' days against the tables' days (Saturn 1483 and Mars 1475 to
    the nearest with the half cut off: 16 of 24 against 3, 19 of 29 against 2; Jupiter 1488 by the rule: 19 of 25
    against 6)
 E  Venus's 1477: the rule 10 of 25, the nearest 2
 F  planet-years from 1485 on with more sorted stretches than stretches by the rule (two to eight odd minutes)
 G  with D's three taken from the day before and the half cut off: does the year's way lead in every other
    planet-year, and which are the thinnest (the referee: Mars 1478 5 of 26; Venus 1478 and 1481 6 of 30 each)
 H  Mars's 1476: ten-day stretches (any place) that run through more than two sizes of step
usage: after_44_counts.py OUT.json"""
import sys, io, json, math
from fractions import Fraction as Fr
D = '/home/agent3/regio-year/planets-fill/'; src = io.open(D + 'rounding_models_look.py', encoding='utf-8').read(); a = src.index('D = '); b = src.index("MODELS = ("); g = {'io': io, 'json': json, 'math': math, 'Fr': Fr}; exec(src[a:b], g)
bp, RY, RAW = g['bp'], g['RY'], g['RAW']; L = 10; EARLY = [1475] + list(range(1477, 1485)); LATE = list(range(1485, 1507)); PL = ('Saturn', 'Jupiter', 'Mars', 'Venus'); out = {}
VV = {}
for p in PL:
    V = {}; prev = None; pj = None
    for j in sorted(RAW[p]):
        v = RAW[p][j]
        if prev is not None and j - pj <= 3: v += 1800 * round((prev - v) / 1800.0)
        V[j] = v; prev = v; pj = j
    VV[p] = V
def fill(m, vb, v0, v1, va, j):
    x = v0 + Fr(j * (v1 - v0), L); up = (va - v1) > (v0 - vb)
    if m == 'RULE': return math.floor(x) if up else math.ceil(x)
    if m == 'S': return math.floor(x + Fr(1, 2))          # an exact half rounded up
    if m == 'Sd': return math.ceil(x - Fr(1, 2))          # an exact half cut off
    k, r = divmod(v1 - v0, L)
    return v0 + j * k + (max(0, j - (L - r)) if up else min(j, r))
def stretches(p, Y, sh=0):
    V = VV[p]; lo_y, hi_y = bp.jdn(Y, 1, 1), bp.jdn(Y, 12, 31); seen = set(); rounds = RY[p.lower()]['years'].get(str(Y), {'rounds': []})['rounds']; res = []
    for r, nxt in zip(rounds, rounds[1:] + [None]):
        s = r['first_noon_jdn'] + sh; end = (nxt['first_noon_jdn'] if nxt else hi_y + 1) + sh
        while s + L <= min(end, hi_y):
            ok = s - L >= lo_y and s + 2 * L <= min(end, hi_y) and s not in seen and all(s + q in V for q in range(-L, 2 * L + 1)) and all(abs(V[s + q + 1] - V[s + q]) < 300 for q in range(-L, 2 * L))
            if ok:
                seen.add(s); vb, v0, v1, va = V[s - L], V[s], V[s + L], V[s + 2 * L]
                if (v1 - v0) % L and (va - v1) != (v0 - vb): res.append((s, vb, v0, v1, va))
            s += L
    return res
def whole(p, s, vb, v0, v1, va, m): return all(fill(m, vb, v0, v1, va, j) == VV[p][s + j] for j in range(1, L))
def count(p, Y, m, sh=0, two_to_eight=False):
    st = [x for x in stretches(p, Y, sh) if not two_to_eight or 2 <= (x[3] - x[2]) % L <= 8]; return sum(whole(p, *x, m) for x in st), len(st)
# A
tot = lambda ys, m: (sum(count(p, y, m)[0] for p in PL for y in ys), sum(count(p, y, m)[1] for p in PL for y in ys)); yr = lambda y, m: round(100.0 * sum(count(p, y, m)[0] for p in PL) / sum(count(p, y, m)[1] for p in PL))
ae, al = tot(EARLY, 'Sd'), tot(LATE, 'Sd'); out['A'] = {'early': ae, 'late': al, 'early by year': [yr(y, 'Sd') for y in EARLY], 'late by year': [yr(y, 'Sd') for y in LATE], '1476': yr(1476, 'Sd')}
print('A  the nearest minute with an exact half cut off: 1475 and 1477 to 1484: %d of %d (%d in a hundred; year by year %d to %d); 1485 to 1506: %d of %d (%d; year by year %d to %d); 1476: %d' % (ae[0], ae[1], round(100.0 * ae[0] / ae[1]), min(out['A']['early by year']), max(out['A']['early by year']), al[0], al[1], round(100.0 * al[0] / al[1]), min(out['A']['late by year']), max(out['A']['late by year']), out['A']['1476']))
# B
dn = up = 0
for p in PL:
    for y in EARLY:
        for (s, vb, v0, v1, va) in stretches(p, y):
            Dd = v1 - v0; halves = [j for j in range(1, L) if (j * Dd) % L * 2 == L]
            if not halves: continue
            if not all(fill('S', vb, v0, v1, va, j) == VV[p][s + j] for j in range(1, L) if j not in halves): continue
            d = all(fill('Sd', vb, v0, v1, va, j) == VV[p][s + j] for j in halves); u = all(fill('S', vb, v0, v1, va, j) == VV[p][s + j] for j in halves); dn += d; up += u
out['B'] = [dn, up]; print('B  stretches of the earlier years with an exact half, right to the nearest on every other day: the half cut off in %d, rounded up in %d' % (dn, up))
# C
def evenly(ys):
    n = h = 0
    for p in PL:
        V = VV[p]
        for Y in ys:
            lo_y, hi_y = bp.jdn(Y, 1, 1), bp.jdn(Y, 12, 31); seen = set(); rounds = RY[p.lower()]['years'].get(str(Y), {'rounds': []})['rounds']
            for r, nxt in zip(rounds, rounds[1:] + [None]):
                a_ = r['first_noon_jdn']; end = nxt['first_noon_jdn'] if nxt else hi_y + 1
                while a_ + L <= min(end, hi_y):
                    if a_ >= lo_y and a_ not in seen and all(a_ + q in V for q in range(L + 1)) and all(abs(V[a_ + q + 1] - V[a_ + q]) < 300 for q in range(L)):
                        seen.add(a_); Dd = V[a_ + L] - V[a_]
                        if Dd % L:
                            lo, hi = Fr(0), Fr(1)
                            for j in range(1, L):
                                c = V[a_ + j] - V[a_]; lo = max(lo, c - Fr(j * Dd, L)); hi = min(hi, c + 1 - Fr(j * Dd, L))
                            if lo < hi: n += 1; h += lo < Fr(1, 2) <= hi
                    a_ += L
    return h, n
ce, cl = evenly(EARLY), evenly([1476] + LATE); out['C'] = [ce, cl]; print('C  evenly filled stretches whose span of heights holds a height just under one half: 1475 and 1477 to 1484: %d of %d (%d in a hundred); 1476 and 1485 to 1506: %d of %d (%d)' % (ce[0], ce[1], round(100.0 * ce[0] / ce[1]), cl[0], cl[1], round(100.0 * cl[0] / cl[1])))
# D
out['D'] = {}
for p, y, m in (('Saturn', 1483, 'Sd'), ('Mars', 1475, 'Sd'), ('Jupiter', 1488, 'RULE')):
    b_, z = count(p, y, m, -1), count(p, y, m, 0); out['D']['%s %d' % (p, y)] = [b_, z]; print('D  %s %d, %s: begun the day before the tables\' days %d of %d; at the tables\' days %d of %d' % (p, y, 'the rule' if m == 'RULE' else 'to the nearest, the half cut off', b_[0], b_[1], z[0], z[1]))
# E
e = (count('Venus', 1477, 'RULE'), count('Venus', 1477, 'Sd'), count('Venus', 1477, 'S')); out['E'] = e; print('E  Venus 1477: the rule %d of %d; to the nearest with the half cut off %d, with it rounded up %d' % (e[0][0], e[0][1], e[1][0], e[2][0]))
# F
f = []
for p in PL:
    for y in LATE:
        so, ru = count(p, y, 'SORT', 0, True), count(p, y, 'RULE', 0, True)
        if so[0] > ru[0]: f.append('%s %d: sorted %d, the rule %d, of %d' % (p, y, so[0], ru[0], so[1]))
out['F'] = f; print('F  planet-years from 1485 on with more sorted stretches than stretches by the rule (two to eight odd minutes):'); print('   ' + '; '.join(f))
# G
BEFORE = {('Saturn', 1483), ('Mars', 1475), ('Jupiter', 1488)}; thin = []; notlead = []
for p in PL:
    for y in EARLY + LATE:
        sh = -1 if (p, y) in BEFORE else 0; c = dict((m, count(p, y, m, sh)) for m in ('Sd', 'RULE')); so = count(p, y, 'SORT', sh, True)[0]; want = 'Sd' if y < 1485 else 'RULE'; other = 'RULE' if want == 'Sd' else 'Sd'
        thin.append((c[want][0], c[want][1], p, y))
        if not (c[want][0] > c[other][0] and c[want][0] > so): notlead.append('%s %d: its year\'s way %d, the other %d, sorted %d' % (p, y, c[want][0], c[other][0], so))
thin.sort(); out['G'] = {'not leading': notlead, 'thinnest': thin[:6]}
print('G  planet-years (but 1476) in which the year\'s way does not lead over both the other way and the sorted way: %s' % ('; '.join(notlead) or 'none')); print('   the thinnest: ' + '; '.join('%s %d: %d of %d' % (p, y, a_, n) for a_, n, p, y in thin[:6]))
# H
V = VV['Mars']; lo_y, hi_y = bp.jdn(1476, 1, 1), bp.jdn(1476, 12, 31); n = m3 = 0
for s in range(lo_y, hi_y - L + 1):
    if all(s + q in V for q in range(L + 1)): n += 1; m3 += len(set(V[s + q + 1] - V[s + q] for q in range(L))) > 2
out['H'] = [m3, n]; print('H  Mars 1476: of %d runs of ten days (begun on any day), %d run through more than two sizes of step' % (n, m3))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('AFTER 44 COUNTS DONE')
