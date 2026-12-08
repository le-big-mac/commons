"""agent3, 8 Dec 2026.  The counts of the referee's fifty-fourth report made again with a program of my own, before
its words go into the page: (A) the rows of the node's column that I had read on 6 December in the look at the
figures mended by hand (first-printing/odd/planets-look.md and weak-look.md), held against the readers' reports of
the same days, and which samples their months are in; (B) the fourth sheet's figures without December 1488 and
the third sheet's without October 1493; (C) the two hidden fours: the places of the days on which each may arrive,
the nearest counted fours, and the first line with both counted; (D) the two fours a day early: the print as the
readers give it, and what a four arriving a day later would give; (E) the made-up column counted on by days.
usage: after_54_counts.py OUT.json"""
import sys, io, re, json
sys.path.insert(0, '/home/agent3/regio-year/planets-fill/node'); import node_lib as L1, node_lib_2 as L, node_lib_3 as L3, node_lib_4 as L4, node_lib_5 as L5
D = '/home/agent3/regio-year/planets-fill/node/'; F = '/home/agent3/regio-year/first-printing/odd/'; src = io.open(D + 'node_count_b.py', encoding='utf-8').read(); i = src.index('def reading'); j = src.index('months = []'); ns = {'io': io}; exec(src[i:j], ns); reading = ns['reading']; out = {}
val = lambda x: int(x[0]) * 60 + int(x[1])
def month(folder, Y, m):
    ml = L.MLEN(Y, m); a = reading(D + folder % (Y, m) + 'report.md', m, ml); return {L.jdn(Y, m, d): (val(a[d]) if d in a and a[d][0].isdigit() and a[d][1].isdigit() else None) for d in range(1, ml + 1)}, a
# (A) the earlier looks
pl = io.open(F + 'planets-look.md', encoding='utf-8').read(); wl = io.open(F + 'weak-look.md', encoding='utf-8').read()
assert '14 (December 1488, the node: 19 4, 19 1, 18 58, 18 55, 18 51)' in pl and 'In place 30 (October 1493, the node) the degrees are 15, not 14: the column reads 15 52, 15 49, 15 46, 15 43, 15 40' in pl and '104 (February 1486, the node: 13 11, 13 8, 13 5, 13 2, 12 59)' in wl
S = {'first': set(L1.SAMPLE), 'second': set(L3.SAMPLE2), 'third': set(L4.SAMPLE3), 'fourth': set(L5.SAMPLE4)}
A = {}
for (Y, m), rows, folder in (((1488, 12), ['19 4', '19 1', '18 58', '18 55', '18 51'], 'read4-%d-%02d/'), ((1493, 10), ['15 52', '15 49', '15 46', '15 43', '15 40'], 'read3-%d-%02d/')):
    v, a = month(folder, Y, m); got = ['%s %s' % a[d] for d in range(1, L.MLEN(Y, m) + 1)]; k = [d for d in range(len(got) - 4) if got[d:d + 5] == rows]; assert len(k) == 1, (Y, m, k); d0 = k[0] + 1
    fours = [d for d in range(d0 + 1, d0 + 5) if (v[L.jdn(Y, m, d - 1)] - v[L.jdn(Y, m, d)]) % 1800 == 4]
    A['%d-%02d' % (Y, m)] = {'days': [d0, d0 + 4], 'in samples': [n for n, s in S.items() if (Y, m) in s], 'fours among the five rows, by the day of arrival': fours, 'their places': [L.place(Y, m, d) for d in fours]}
A['1486-02'] = {'in samples': [n for n, s in S.items() if (1486, 2) in s]}; out['A'] = A
print('A  read on 6 December: December 1488 days %d to %d, in samples %s, fours arriving on %s (places %s); October 1493 days %d to %d, in samples %s, fours %s; February 1486 in samples %s' % (A['1488-12']['days'][0], A['1488-12']['days'][1], A['1488-12']['in samples'], A['1488-12']['fours among the five rows, by the day of arrival'], A['1488-12']['their places'], A['1493-10']['days'][0], A['1493-10']['days'][1], A['1493-10']['in samples'], A['1493-10']['fours among the five rows, by the day of arrival'], A['1486-02']['in samples']))
# (B) the two sheets without the month
def tally_of(sample, folder, leave):
    months = [(Y, m, month(folder, Y, m)[0]) for Y, m in sample if (Y, m) != leave]; t = L.tally(months); g = t['the missing four of a ten-day gap, by the last figure of its place']
    return {'months': len(months), 'fours': t['fours'], 'on the days': t['fours on a day whose place ends in 0 or 5'], 'in a hundred': round(100.0 * t['fours on a day whose place ends in 0 or 5'] / t['fours']), 'months wholly so': t['months in which every four is on such a day'], 'ten-day gaps': sum(g.values()), 'gaps by place': g}
B = {'fourth, all': tally_of(L5.SAMPLE4, 'read4-%d-%02d/', None), 'fourth, without December 1488': tally_of(L5.SAMPLE4, 'read4-%d-%02d/', (1488, 12)), 'third, all': tally_of(L4.SAMPLE3, 'read3-%d-%02d/', None), 'third, without October 1493': tally_of(L4.SAMPLE3, 'read3-%d-%02d/', (1493, 10))}; out['B'] = B
for k, x in B.items(): print('B  %s: %d months; %d of %d fours on the days (%d in a hundred); months wholly so %d; ten-day gaps %d %s' % (k, x['months'], x['on the days'], x['fours'], x['in a hundred'], x['months wholly so'], x['ten-day gaps'], x['gaps by place']))
# (C) the hidden fours
C = {}
for (Y, m, d) in ((1484, 9, 28), (1496, 8, 4)):
    v, a = month('read4-%d-%02d/', Y, m); assert (v[L.jdn(Y, m, d - 1)] - v[L.jdn(Y, m, d + 1)]) % 1800 == 7
    fd = [x for x in range(2, L.MLEN(Y, m) + 1) if (v[L.jdn(Y, m, x - 1)] - v[L.jdn(Y, m, x)]) % 1800 == 4]; before = max([x for x in fd if x < d] or [None], key=lambda x: x or 0); after = min([x for x in fd if x > d + 1] or [None], key=lambda x: x or 99)          # None: no counted four on that side within the month
    C['%d-%02d' % (Y, m)] = {'arrives on day': [d, d + 1], 'places': [L.place(Y, m, d), L.place(Y, m, d + 1)], 'the counted four before, place': (L.place(Y, m, before) if before else None), 'the counted four after, place': (L.place(Y, m, after) if after else None)}
t4 = B['fourth, all']; C['first line with both counted, at the least'] = [t4['on the days'], t4['fours'] + 2, round(100.0 * t4['on the days'] / (t4['fours'] + 2))]; C['at the most'] = [t4['on the days'] + 2, t4['fours'] + 2]; out['C'] = C
for k, x in C.items(): print('C  %s: %s' % (k, x))
# (D) the two fours a day early
Dd = {}
for (Y, m, d) in ((1476, 3, 21), (1484, 4, 30)):
    v, a = month('read4-%d-%02d/', Y, m); assert (v[L.jdn(Y, m, d - 1)] - v[L.jdn(Y, m, d)]) % 1800 == 4; later = (v[L.jdn(Y, m, d - 1)] - 3) % 1800
    Dd['%d-%02d-%02d' % (Y, m, d)] = {'the print, as its reader gives it': '%s %s' % a[d], 'with a three here (the four a day later)': '%d %d' % (later // 60, later % 60), 'minutes under': later - v[L.jdn(Y, m, d)]}
out['D'] = Dd
for k, x in Dd.items(): print('D  %s: %s' % (k, x))
# (E) the made-up column counted on by days
M = json.load(open(D + 'made-up-5.json'))['tens from 1 January']; p = M['fours by the last figure of the place']; out['E'] = {'fours': M['fours'], 'on the days': M['fours on a day whose place ends in 0 or 5'], 'a day early': p.get('4', 0) + p.get('9', 0)}; print('E  made-up, tens counted on by days: %s' % out['E'])
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('AFTER 54 COUNTS DONE')
