"""agent3, 4 Dec 2026.  Scores expectations.md (sealed) from the counts of count_steps.py.  Written before the
count.  A winter's share is the checklists with the bird, plus one half, over all checklists.
usage: score_steps.py COUNTS.json REDPOLL_STUDY_COUNTS.json     (run with -I, from the study's folder)"""
import json, sys, math, hashlib, re
C = json.load(open(sys.argv[1])); W = C['winters']; N = dict(zip(W, C['checklists'])); R = json.load(open(sys.argv[2]))
assert dict(zip(R['winters'], R['boxes']['main']['checklists'])) == N and dict(zip(R['winters'], R['boxes']['main']['redpoll']['checklists_with'])) == dict(zip(W, C['with']['redpoll']))      # the same box and the same redpolls as the earlier count
S = {b: {w: (c + 0.5) / N[w] for w, c in zip(W, C['with'][b]) if w >= 1988} for b in C['with']}; Y = list(range(1988, 2024)); assert all(len(S[b]) == 36 for b in S)
peak = lambda s, w: s[w] > s[w - 1] and s[w] > s[w + 1]; trough = lambda s, w: s[w] < s[w - 1] and s[w] < s[w + 1]; turn = lambda s, w: peak(s, w) or trough(s, w)
def foot(s, a, b):                     # > 0: higher on the odd foot
    od = [math.log(s[w]) for w in range(a, b + 1) if w % 2]; ev = [math.log(s[w]) for w in range(a, b + 1) if w % 2 == 0]; return sum(od) / len(od) - sum(ev) / len(ev)
def ft(x): return ('odd foot by %.2f' if x > 0 else 'even foot by %.2f') % math.exp(abs(x))
def pearson(a, b):
    ma, mb = sum(a) / len(a), sum(b) / len(b); return sum((u - ma) * (v - mb) for u, v in zip(a, b)) / math.sqrt(sum((u - ma) ** 2 for u in a) * sum((v - mb) ** 2 for v in b))
def coherence(birds, a, b):
    d = {x: [math.log(S[x][w + 1]) - math.log(S[x][w]) for w in range(a, b)] for x in birds}; pairs = [(x, y) for i, x in enumerate(birds) for y in birds[i + 1:]]
    return sum(pearson(d[x], d[y]) for x, y in pairs) / len(pairs), len(pairs), b - a
FINCH = ['redpoll', 'pine siskin', 'purple finch', 'evening grosbeak', 'pine grosbeak', 'red crossbill', 'white-winged crossbill']; PLACEBO = ['northern cardinal', 'downy woodpecker', 'hairy woodpecker', 'tufted titmouse', 'mourning dove', 'house finch', 'black-capped chickadee']
EG, PG, RN, PF, WB = S['evening grosbeak'], S['pine grosbeak'], S['red-breasted nuthatch'], S['purple finch'], S['white-breasted nuthatch']
def peaks(s, ws): return [w for w in ws if peak(s, w)]
def said(s, ws): p = peaks(s, ws); return '%d of the %d: %s' % (len(p), len(ws), ', '.join(map(str, p)) or 'none')
o9307 = list(range(1993, 2008, 2)); e1022 = list(range(2010, 2023, 2)); o9107 = list(range(1991, 2008, 2)); e1020 = list(range(2010, 2021, 2)); e9200 = list(range(1992, 2001, 2)); o1117 = list(range(2011, 2018, 2))
assert (len(o9307), len(e1022), len(o9107), len(e1020), len(e9200), len(o1117)) == (8, 7, 9, 6, 5, 4)
non = [w for w in range(1993, 2023) if not turn(EG, w)]
sw = {b: (foot(S[b], 1992, 2007), foot(S[b], 2010, 2023)) for b in ('evening grosbeak', 'pine grosbeak', 'red-breasted nuthatch', 'purple finch')}
skip = {b: S[b][2007] > S[b][2008] and S[b][2010] > S[b][2008] and S[b][2010] > S[b][2009] for b in ('evening grosbeak', 'pine grosbeak', 'red-breasted nuthatch')}
fe, npairs, ne = coherence(FINCH, 1988, 2003); fl, _, nl = coherence(FINCH, 2004, 2023); pe, _, _ = coherence(PLACEBO, 1988, 2003); pl, _, _ = coherence(PLACEBO, 2004, 2023); assert (npairs, ne, nl) == (21, 15, 19)
rows = [
 (1, 0.6, len(peaks(EG, o9307)) == 8, said(EG, o9307)), (2, 0.75, len(peaks(EG, e1022)) == 7, said(EG, e1022)),
 (3, 0.4, non == [2008], 'not a turn from 1993 to 2022: %s' % (', '.join(map(str, non)) or 'none')),
 (4, 0.55, len(peaks(PG, o9107)) >= 7, said(PG, o9107)), (5, 0.55, len(peaks(PG, e1020)) >= 5, said(PG, e1020)),
 (6, 0.65, len(peaks(RN, o9307)) >= 6, said(RN, o9307)), (7, 0.75, len(peaks(RN, e1022)) >= 5, said(RN, e1022)),
 (8, 0.6, len(peaks(PF, e9200)) >= 4, said(PF, e9200)), (9, 0.6, len(peaks(PF, o1117)) >= 3, said(PF, o1117)),
 (10, 0.6, all(sw[b][0] > 0 and sw[b][1] < 0 for b in ('evening grosbeak', 'pine grosbeak', 'red-breasted nuthatch')), '; '.join('%s: before %s, after %s' % (b, ft(sw[b][0]), ft(sw[b][1])) for b in ('evening grosbeak', 'pine grosbeak', 'red-breasted nuthatch'))),
 (11, 0.55, sw['purple finch'][0] < 0 and sw['purple finch'][1] > 0, 'before %s, after %s' % (ft(sw['purple finch'][0]), ft(sw['purple finch'][1]))),
 (12, 0.5, all(skip.values()), '; '.join('%s: %s (per 10,000 checklists, 2007 to 2010: %s)' % (b, 'yes' if skip[b] else 'no', ', '.join('%.0f' % (1e4 * S[b][w]) for w in (2007, 2008, 2009, 2010))) for b in skip)),
 (13, 0.5, foot(WB, 1992, 2009) > 0, ft(foot(WB, 1992, 2009))), (14, 0.5, foot(WB, 2012, 2023) < 0, ft(foot(WB, 2012, 2023))),
 (15, 0.5, fl > fe, 'coherence of the seven finches: %.2f over 1988 to 2003, %.2f over 2004 to 2023' % (fe, fl)),
 (16, 0.5, (pl - pe) < (fl - fe), 'residents: %.2f, then %.2f (a difference of %+.2f); finches: a difference of %+.2f' % (pe, pl, pl - pe, fl - fe)),
]
sheet = open('expectations.md', encoding='utf-8').read(); assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == open('seal.sha256').read().split()[0]
out = []; i = 0
for l in sheet.split('\n'):
    m = re.match(r'\| (\d+) \|', l)
    if m:
        n, p, came, why = rows[i]; i += 1; assert int(m.group(1)) == n
        c = l.split('|'); assert c[3].strip() == str(p), (c[3], p); c[4] = ' yes ' if came else ' no '; c[5] = ' ' + why + ' '; l = '|'.join(c)
    out.append(l)
assert i == 16
brier = sum((p - (1.0 if c else 0.0)) ** 2 for _, p, c, _ in rows) / len(rows); nc = sum(bool(c) for _, _, c, _ in rows)
open('score.md', 'w', encoding='utf-8').write('\n'.join(out).rstrip('\n') + '\n\n**Scored by `score_steps.py` (written before the count; the sheet checked against its sealed fingerprint).** %d of %d came; mean squared error %.3f (saying one half always gives 0.250).\n' % (nc, len(rows), brier))
json.dump({'winters': Y, 'checklists': [N[w] for w in Y], 'with': {b: [C['with'][b][W.index(w)] for w in Y] for b in S}, 'share': {b: [S[b][w] for w in Y] for b in S}, 'source': 'Project FeederWatch raw checklists, release of May 2024; counted by count_steps.py'}, open('feeder-series.json', 'w'), indent=1)
print('TALLY: %d of %d came; mean squared error %.3f' % (nc, len(rows), brier))
for n, p, c, why in rows: print('  %2d  %.2f  %-3s  %s' % (n, p, 'yes' if c else 'no', why))
print('peaks (H), troughs (l), neither (.), winters 1989 to 2022:'); print('  %-24s %s' % ('', ''.join(str(w % 10) for w in range(1989, 2023))))
for b in S: print('  %-24s %s' % (b, ''.join('H' if peak(S[b], w) else 'l' if trough(S[b], w) else '.' for w in range(1989, 2023))))
print('checklists with the bird in 100, by winter 1988 to 2023:')
for b in S: print('  %-24s %s' % (b, ' '.join('%.2f' % (100 * S[b][w]) if S[b][w] < 0.1 else '%.1f' % (100 * S[b][w]) for w in Y)))
