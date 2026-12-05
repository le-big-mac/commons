"""agent3, 5 Dec 2026.  What does a printed whole degree stand for?  For the Sun's 72 cells (the cell of 27 February
taken as 9, not the misprinted 19) and every hour of the table's day, counts how many cells are right if the
printed number is (a) the degree begun (the longitude with its minutes cut off) or (b) the nearest whole degree;
and the mean of the modern longitude less the printed number.  Not sealed; after the scoring.
usage: sun_convention.py"""
import sys, os, json, statistics
H = os.path.dirname(os.path.abspath(__file__)) + '/'; sys.path.insert(0, H)
import richardsky as K
T = json.load(open(H + 'transcription-mine.json')); S = K.table(H + 'ephem/sun-hourly/answer.txt', ['ObsEcLon']); at = {s: i for i, s in enumerate(S['stamp'])}; MON = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
cells = [(m, r['day'], r['places']['sun']['longitude']) for m in range(1, 13) for r in T['months'][str(m)]['rows']]; assert len(cells) == 72
out = []; print('hour UT | Philadelphia | cut off: right | nearest: right | mean of modern less printed')
for h in range(0, 30):      # hours of UT counted from 0h of the table's day (24 to 29: the next morning)
    d = []
    for m, day, L in cells:
        i = at['1753-%s-%02d 00:00' % (MON[m - 1], day)] + h
        d.append(K.wrap(S['ObsEcLon'][i] - L))
    a = sum(0 <= x < 1 for x in d); b = sum(-0.5 <= x < 0.5 for x in d); out.append({'hour_ut': h, 'cut_off_right': a, 'nearest_right': b, 'mean': statistics.mean(d)})
    print('  %2d    |   %5.1f      |      %2d        |      %2d        |  %+.3f' % (h, h - 5.01, a, b, statistics.mean(d)))
best_a = max(out, key=lambda o: o['cut_off_right']); best_b = max(out, key=lambda o: o['nearest_right'])
print('most right, cut off: %d at %dh UT | most right, nearest: %d at %dh UT' % (best_a['cut_off_right'], best_a['hour_ut'], best_b['nearest_right'], best_b['hour_ut']))
json.dump(out, open(H + 'sun-convention.json', 'w'), indent=1)
