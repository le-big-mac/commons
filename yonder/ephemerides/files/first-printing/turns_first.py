"""agent3, 6 Dec 2026.  Are the two shifted turns of the Moon (10 October to 6 November 1485; 6 January to 2
February 1493) and the run of 16 to 19 April 1491 in Regiomontanus's own printing too?  For each pair of months
one reader read the Munich copy whole (line-1485-10/days.md, line-1493-01/days.md, line-1491-04/days.md); each
day's Sun and Moon is set beside the reading of Ratdolt's printing made earlier (Venice for 1485:
../earlier/october/days-A.md; Augsburg for 1493: ../second-year/days-A1.md; Augsburg for 1491:
../earlier/april/days-A.md).  Prints every day on which a number differs.     usage: turns_first.py OUT.json"""
import sys, json, re
R = '/home/agent3/regio-year/'
SRC = {'1485': (R + 'first-printing/line-1485-10/days.md', R + 'earlier/october/days-A.md', (10, 11), 'Venice'), '1493': (R + 'first-printing/line-1493-01/days.md', R + 'second-year/days-A1.md', (1, 2), 'Augsburg'), '1491': (R + 'first-printing/line-1491-04/days.md', R + 'earlier/april/days-A.md', (4, 5), 'Augsburg')}
DIM = {1: 31, 2: 28, 4: 30, 5: 31, 10: 31, 11: 30}
def table(p, months): return {(int(f[1]), int(f[2])): f[3:7] for f in ([x.strip() for x in ln.split('|')] for ln in open(p, encoding='utf-8').read().splitlines() if ln.startswith('day |')) if len(f) >= 7 and f[1].isdigit() and f[2].isdigit() and int(f[1]) in months}
out = {}
for y, (fp, rp, months, name) in SRC.items():
    F, G = table(fp, months), table(rp, months); days = [(m, d) for m in months for d in range(1, DIM[m] + 1)]; assert all(k in G for k in days), y
    moon = sum(1 for k in days if k in F and F[k][2:] == G[k][2:]); sun = sum(1 for k in days if k in F and F[k][:2] == G[k][:2]); apart = [{'month': k[0], 'day': k[1], 'first': F.get(k), 'ratdolt': G[k]} for k in days if k not in F or F[k] != G[k]]
    out[y] = {'days': len(days), 'days_read': sum(1 for k in days if k in F), 'moon_same': moon, 'sun_same': sun, 'apart': apart, 'ratdolt_printing': name}
    print('%s, months %02d and %02d: days %d, read from the first printing %d; the Moon the same as in the %s printing on %d; the Sun on %d' % (y, months[0], months[1], len(days), out[y]['days_read'], name, moon, sun))
    for a in apart: print('    %02d-%02d: first printing %s | %s %s' % (a['month'], a['day'], ' '.join(a['first']) if a['first'] else 'not given', name, ' '.join(a['ratdolt'])))
    if y == '1491':
        four = [(4, d) for d in (16, 17, 18, 19)]; out[y]['april_16_to_19_same'] = sum(1 for k in four if k in F and F[k][2:] == G[k][2:]); print('    16 to 19 April: the Moon the same on %d of 4 days (%s)' % (out[y]['april_16_to_19_same'], '; '.join('%d April: %s' % (k[1], ' '.join(F[k][2:]) if k in F else 'not given') for k in four)))
json.dump(out, open(sys.argv[1], 'w'), indent=1)
