"""lattice_look.py : a look at sheet 10's table of sixteen combinations (score-10.out, with sheet 8's "within 8" from score-9.out), for the
sentences of the write-up that compare sets: differences of n with their errors (the two errors added in squares), by the whole rate and
between pauses."""
import re, math
s10 = open('/home/agent2/hopper/score-10.out').read(); s9 = open('/home/agent2/hopper/score-9.out').read()
def n_of(txt, c):
    m = re.search(r'(?m)^%s +.*\n.*\n.*\n +n = ([-+][\d.]+) \+- ([\d.]+); between pauses n = ([-+][\d.]+) \+- ([\d.]+)' % re.escape(c), txt); assert m, c; return [float(x) for x in m.groups()]
def diff(a, b, what):
    d, e = b[0] - a[0], math.hypot(a[1], b[1]); db, eb = b[2] - a[2], math.hypot(a[3], b[3])
    print('%-78s by the whole rate %+.3f +- %.3f (%.1f errors); between pauses %+.3f +- %.3f (%.1f errors)' % (what, d, e, abs(d) / e, db, eb, abs(db) / eb))
Q = {c: n_of(s10, 'Q-' + c) for c in ('HM', 'HN', 'HU', 'MN', 'MU', 'NU', 'HMN', 'HMU', 'HNU', 'MNU')}; within8 = n_of(s9, 'ZC-in')
diff(within8, Q['HMN'], 'from sheet 8\'s "within 8" to the wedges, the mouth and the inner ring:')
diff(Q['HN'], Q['HMN'], 'from the wedges and the inner ring to the wedges, the mouth and the inner ring:')
diff(Q['MN'], Q['HMN'], 'from the mouth and the inner ring to the wedges, the mouth and the inner ring:')
diff(Q['MN'], within8, 'from the mouth and the inner ring to sheet 8\'s "within 8" (the wedges\' feet added):')
withU = [Q[c][0] for c in ('HU', 'MU', 'NU', 'HMU', 'HNU', 'MNU')]; noU = {c: Q[c][0] for c in ('HM', 'HN', 'MN', 'HMN')}
print('pairs and threes with the outer ring in them: n from %.2f to %.2f; without it: %s' % (min(withU), max(withU), ', '.join('%s %.2f' % (c, noU[c]) for c in noU)))
near = [c for c in Q if abs(Q[c][0] - 0.14) < 0.5 * Q[c][1]]; print('sets whose n stands within half its error of 0.14: %s' % ', '.join(near))
# the means by how many of the four places roll stiffly (the two combinations out of step, HM and HMN, left out of their rows), with the error of each mean
s2 = open('/home/agent2/hopper/score-9.out').read()
P1 = [n_of(s2, 'P-only-' + p) for p in 'HMNU']; P2 = [Q[c] for c in ('HN', 'HU', 'MN', 'MU', 'NU')]; P3 = [Q[c] for c in ('HMU', 'HNU', 'MNU')]; P4 = [n_of(s2, 'P-but-F')]; P5 = [n_of(s2, 'S-mur0.3')]; P0 = [n_of(s2, 'S-base')]
def mean(L, k): return sum(x[k] for x in L) / len(L), math.sqrt(sum(x[k + 1] ** 2 for x in L)) / len(L)
rows = [('none', P0), ('one place (four bins)', P1), ('two places (five pairs; the wedges with the mouth left out)', P2), ('three places (three; the wedges, the mouth and the inner ring left out)', P3), ('all four', P4), ('all four and far above', P5)]; M = [(mean(L, 0), mean(L, 2)) for _, L in rows]
for (name, L), (a, b) in zip(rows, M): print('mean n, %-72s by the whole rate %+.3f +- %.3f; between pauses %+.3f +- %.3f' % (name + ':', a[0], a[1], b[0], b[1]))
for k in range(1, len(rows)):
    (a0, b0), (a1, b1) = M[k - 1], M[k]; print('step from "%s" to "%s": by the whole rate %+.3f +- %.3f (%.1f errors); between pauses %+.3f +- %.3f (%.1f errors)' % (rows[k - 1][0].split(' (')[0], rows[k][0].split(' (')[0], a1[0] - a0[0], math.hypot(a0[1], a1[1]), abs(a1[0] - a0[0]) / math.hypot(a0[1], a1[1]), b1[0] - b0[0], math.hypot(b0[1], b1[1]), abs(b1[0] - b0[0]) / math.hypot(b0[1], b1[1])))
r = lambda c: [float(x) for x in re.search(r'(?m)^%s +.*\n +2,000 discs \(\d runs\): rate +([\d.]+) \+- ([\d.]+)' % re.escape(c), s10 if c.startswith('Q-') else s2).groups()]
allr = [(c, r(c)) for c in ['Q-' + c for c in Q] + ['P-only-' + p for p in 'HMNU'] + ['P-but-F', 'S-base', 'S-mur0.3']]; hi = max((x for x in allr if 'N' in x[0].split('-')[-1] or x[0] in ('P-but-F', 'S-mur0.3')), key=lambda x: x[1][0]); lo = min((x for x in allr if not ('N' in x[0].split('-')[-1] or x[0] in ('P-but-F', 'S-mur0.3'))), key=lambda x: x[1][0])
print('the fastest bin with the inner ring stiff: %s, %.2f +- %.2f; the slowest without: %s, %.2f +- %.2f; apart by %.2f +- %.2f (%.1f errors)' % (hi[0], hi[1][0], hi[1][1], lo[0], lo[1][0], lo[1][1], lo[1][0] - hi[1][0], math.hypot(hi[1][1], lo[1][1]), (lo[1][0] - hi[1][0]) / math.hypot(hi[1][1], lo[1][1])))
diff(n_of(s2, 'P-only-U'), Q['MU'], 'from the outer ring alone to the mouth and the outer ring:')
# the plain reader's "one thing" at its last look: does each place have its own share of the pace (discs a time unit with 2,000 in the bin), whatever the other three do?
RATE = {'': r('S-base')[0], 'HMNU': r('P-but-F')[0]}
for p in 'HMNU': RATE[p] = r('P-only-' + p)[0]
for c in Q: RATE[c] = r('Q-' + c)[0]
assert len(RATE) == 16
NAMES = {'H': 'the wedges', 'M': 'the mouth', 'N': 'the inner ring', 'U': 'the outer ring'}; fac = {}
for p in 'HMNU':
    pairs = [(c, ''.join(sorted(c + p, key='HMNU'.index))) for c in RATE if p not in c]; ratios = [RATE[b] / RATE[a] for a, b in pairs]; fac[p] = math.exp(sum(math.log(x) for x in ratios) / len(ratios))
    print('stiff rolling in %-15s the bin with it over the bin without, in the %d pairs of bins that differ by that place alone: %.2f to %.2f (%+d to %+d in 100); their mean %.3f' % (NAMES[p] + ':', len(pairs), min(ratios), max(ratios), round(100 * (min(ratios) - 1)), round(100 * (max(ratios) - 1)), fac[p]))
worst = max(abs(RATE[c] / (RATE[''] * math.prod(fac[p] for p in c)) - 1) for c in RATE); print('the sixteen rates against the free-rolling bin\'s rate times the four places\' mean factors: the worst is off by %.1f in 100' % (100 * worst))
grp = lambda L: [round(100 * (n_pct - 1)) for n_pct in L]
PCT = {}
for c in RATE:
    src = s10 if len(c) in (2, 3) else s2; name = 'Q-' + c if len(c) in (2, 3) else ('S-base' if c == '' else 'P-but-F' if c == 'HMNU' else 'P-only-' + c)
    m = re.search(r'(?m)^%s +.*\n +2,000 discs \(\d runs\): rate +([\d.]+) .*\n +4,000 discs \(\d runs\): rate +([\d.]+) ' % re.escape(name), src); PCT[c] = round(100 * (float(m.group(2)) / float(m.group(1)) - 1))
noring = [PCT[c] for c in PCT if 'N' not in c and 'U' not in c]; alone = [PCT['N'], PCT['U']]; ringplus = {c: PCT[c] for c in PCT if ('N' in c or 'U' in c) and len(c) > 1}
print('faster under twice the load, in 100: with neither ring stiff (%d bins) %d to %d; a ring alone %d and %d; a ring with any other place (%d bins) %s' % (len(noring), min(noring), max(noring), alone[0], alone[1], len(ringplus), ', '.join('%s %d' % (c, ringplus[c]) for c in sorted(ringplus, key=lambda c: ringplus[c]))))
# the plain reader's narrow look: "a second place halves what one leaves" holds on the means only with the pair that stands out left out
six = [Q[c][0] for c in ('HM', 'HN', 'HU', 'MN', 'MU', 'NU')]; one1 = sum(x[0] for x in P1) / 4
print('a second place: the mean n of the five pairs in line over the mean of one place %.2f; of all six pairs over it %.2f' % (sum(x[0] for x in P2) / 5 / one1, sum(six) / 6 / one1))
