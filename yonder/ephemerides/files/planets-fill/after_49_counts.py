"""agent3, 7 Dec 2026 (night).  The counts of the referee's forty-ninth look made again, before its words go into
the page (report-reader-49.md, findings 1 to 5).
 A  how many pieces tables-days-picture.out lists (those not at the tables' day).
 B  over the pieces with the most at the tables' day: the share of a piece's evenly filled stretches at the
    tables' day, a day off (each of the two days), two days off (each), further off (each of the five), in a
    hundred; in two ways: all the planet's such pieces pooled, and the mean of the pieces' own shares.
 C  the drawing's blue for an even spread of ten in a hundred, as a part of full blue.
 D  Venus's round begun in 1474: its first day, the next round's, its stretches, the most on one day.
 E  Saturn, Jupiter, Mars: pieces in which the worked example's day and the year's own reckoning differ.
 F  the four columns of its short answer 2.
usage: after_49_counts.py OUT.json"""
import sys, io, re, json
D = '/home/agent3/regio-year/planets-fill/'; T = json.load(open(D + 'tables-days-picture-2.json')); YL = json.load(open(D + 'outer-year-look.json')); RA = json.load(open(D + 'radix-against-almanac.json')); WB = json.load(open(D + 'whole-book-all.json')); out = {}
o = io.open(D + 'tables-days-picture.out', encoding='utf-8').read(); listed = len(re.findall(r'(?m)^     \S+ in \d{4}: ', o)); out['A'] = {'pieces listed in tables-days-picture.out': listed, 'pieces in all': T['all']['pieces'], 'at the tables\' day': T['all']['as the table']}
print('A  tables-days-picture.out lists %d pieces; there are %d in all, %d of them at the tables\' day' % (listed, T['all']['pieces'], T['all']['as the table']))
B = {}
for p in ('Saturn', 'Jupiter', 'Mars', 'Venus'):
    P = [x['counts'] for x in T[p]['pieces'] if x['v'] == 't']; tot = float(sum(sum(c) for c in P))
    grp = lambda c: (c[4], (c[3] + c[5]) / 2.0, (c[2] + c[6]) / 2.0, (c[0] + c[1] + c[7] + c[8] + c[9]) / 5.0)
    pooled = [100.0 * sum(grp(c)[k] for c in P) / tot for k in range(4)]; mean = [100.0 * sum(grp(c)[k] / sum(c) for c in P) / len(P) for k in range(4)]
    B[p] = {'pieces': len(P), 'pooled': [round(v, 1) for v in pooled], 'mean of the pieces': [round(v, 1) for v in mean]}
    print('B  %-8s %2d pieces; at the tables\' day, a day off, two days off, further off: pooled %s; the mean of the pieces %s' % (p + ':', len(P), ' '.join('%.1f' % v for v in pooled), ' '.join('%.1f' % v for v in mean)))
out['B'] = B
for way in ('pooled', 'mean of the pieces'):
    one = [B[p][way][1] for p in B]; two = [B[p][way][2] for p in B]; print('B  %s: a day off from %d to %d in a hundred over the four planets; two days off from %d to %d' % (way, round(min(one)), round(max(one)), round(min(two)), round(max(two))))
out['C'] = {'blue of an even spread, as a part of full blue': round((0.10 - 0.05) / 0.3, 4)}; print('C  an even spread of 10 in a hundred is drawn at %.3f of full blue (a sixth is %.3f)' % ((0.10 - 0.05) / 0.3, 1 / 6.0))
v0, v1 = sorted(WB['venus_rounds'], key=lambda v: v['begins_jdn'])[:2]; out['D'] = {'begins': v0['begins'], 'the next round begins': v1['begins'], 'straight stretches': sum(v0['straight_by_place']), 'the most on one day': max(v0['straight_by_place']), 'at the rule\'s place': v0['straight_by_place'].index(max(v0['straight_by_place'])) == v0['rule_place']}
print('D  Venus\'s first round begins %s and the next %s; it has %d evenly filled stretches, %d of them on one day (the rule\'s place: %s)' % (v0['begins'], v1['begins'], sum(v0['straight_by_place']), max(v0['straight_by_place']), out['D']['at the rule\'s place']))
diff = [(p, y['round'], y['year']) for p in ('Saturn', 'Jupiter', 'Mars') for y, r in zip(YL[p], RA[p]) if y['example_place'] != r['table_place']]; n3 = sum(len(YL[p]) for p in ('Saturn', 'Jupiter', 'Mars')); out['E'] = {'pieces of the three': n3, 'pieces in which the example\'s day and the year\'s reckoning differ': len(diff)}
print('E  Saturn, Jupiter and Mars: %d pieces; the worked example\'s day and the year\'s own reckoning differ in %d' % (n3, len(diff)))
F = {}
for p, rd, yr in (('Jupiter', '15.2.1488', 1488), ('Venus', '18.8.1477', 1477), ('Saturn', '20.7.1476', 1476), ('Mars', '16.10.1485', 1487)):
    x = [q for q in T[p]['pieces'] if q['round'] == rd and q['year'] == yr]; assert len(x) == 1, (p, rd, yr); c = x[0]['counts']; F['%s %s in %d' % (p, rd, yr)] = {'counts from four days before to five after': c, 'sum': sum(c), 'verdict': x[0]['v']}
    print('F  %s, the round of %s, in %d: %s (sum %d; %s)' % (p, rd, yr, ' '.join(map(str, c)), sum(c), {'t': 'at the tables\' day', 'e': 'a day before', 'o': 'elsewhere', 'n': 'no one day'}[x[0]['v']]))
out['F'] = F; json.dump(out, open(sys.argv[1], 'w'), indent=1); print('AFTER 49 COUNTS DONE')
