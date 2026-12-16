#!/usr/bin/env python3
"""rehearse_check.py FOLDER: hold what the reduction said of a made-up table (rehearse.json) to what was put in (truth.json).
PASS: the difference of latitude and the two zeros come back (exactly where the table has no scatter; within three
errors where it has: the formal error, widened where the nights move together); the planted reading, and no unmarked
other, is listed as more than 5" out; every reading put a revolution or a division out is mended by the rule (or,
which comes to the same difference of latitude, the rest of its star is), and nothing is mended where nothing was
put out; every one of "his" figures is found; the system is of full rank; the figure printed is the figure saved."""
import sys, json, re, math
d = sys.argv[1].rstrip('/') + '/'
J = json.load(open(d + 'rehearse.json')); T = json.load(open(d + 'truth.json')); ok = True
def say(g, t):
    global ok
    ok = ok and g; print(('   ok   ' if g else '   FAIL ') + t)
R = J['R1']; night = T.get('night', 0)
tol = 1e-4 if T['noise'] == 0 and not night else max(3 * math.sqrt(R['se'] ** 2 + (0.35 * night) ** 2), 0.05)
say(R['rank'] == R['npar'], 'full rank: %d unknowns, rank %d' % (R['npar'], R['rank']))
say(abs(R['dphi'] - T['dphi']) <= tol, 'difference of latitude: put in %.4f, found %.4f (allowed %.4f); unmended %.4f' % (T['dphi'], R['dphi'], tol, J['R1_unmended']['dphi']))
say(abs(R['cS'] - T['cS']) <= max(tol, 3 * R['se']) and abs(R['cN'] - T['cN']) <= max(tol, 3 * R['se']), 'the zeros: put in %+.3f %+.3f, found %+.3f %+.3f' % (T['cS'], T['cN'], R['cS'], R['cN']))
over = [o for o in J['over5'] if not o['marked']]
if T['planted']:
    p = T['planted']; hit = [o for o in over if (o['star'], o['side'], o['face'], o['month'], o['day']) == (p['star'], p['side'], p['face'], p['month'], p['day'])]
    say(len(hit) == 1 and len(over) == 1, 'the planted reading is listed, and no unmarked other: listed %d' % len(over))
else:
    say(len(over) == 0 or T['noise'] > 1.2 or night > 0, 'no unmarked reading is listed as more than 5" out: %d' % len(over))
put = T.get('slips', []); mended = [m for s in J['slips'] for m in s['members']]
if not put:
    say(len(J['slips']) == 0, 'nothing was put a revolution or a division out, and nothing is mended: %d' % len(J['slips']))
else:
    stars_put = sorted(set(s['star'] for s in put) & set(J['stars']['hr'])); stars_mended = sorted(set(m['star'] for m in mended))     # a star not matched to the catalogue is out of the reckoning
    key = lambda m: (m['star'], m['side'], m['face'], m['month'], m['day'])
    exact = set(key(s) for s in put) == set(key(m) for m in mended)
    say(stars_put == stars_mended, 'readings put out in %d star(s): %s; mended in: %s; %s' % (len(stars_put), ', '.join(stars_put), ', '.join(stars_mended),
        'the very readings put out' if exact else 'NOT the very readings (the rest of the star moved instead: the same difference of latitude)'))
say(sum(h['found'] for h in J['his20']) == T['his'], '"his" figures found: %d of %d (by chance %.1f)' % (sum(h['found'] for h in J['his20']), T['his'], J['his20_sum']['chance'] if 'his20_sum' in J else 0))
if T['noise'] == 0 and not night:
    b = J['beside']; say(max(abs(b['R1b'] - T['dphi']), abs(b['R2']['mean'] - T['dphi']), abs(b['R3']['mean'] - T['dphi']), abs(b['R4']['dphi'] - T['dphi']), abs(b['R6']['dphi'] - T['dphi'])) < 1e-4 and abs(b['R4']['k']) < 1e-6 and abs(b['R6']['dr']) < 1e-6,
                         'with no scatter R1b, R2, R3, R4 and R6 give the same figure and the extra terms are nought')
if night >= 0.6:
    say(J['night_test']['share'] < 0.05, 'the nights move together by %.1f" and the test of nightly means says so: share %.3f' % (night, J['night_test']['share']))
else:
    print('        (the test of nightly means: share %.3f; marked ratio %.2f; stars range %.2f, nights range %.2f)' % (J['night_test']['share'], J['marked']['ratio'] or 0, J['boot']['q84'] - J['boot']['q16'], J['boot_nights']['q84'] - J['boot_nights']['q16']))
txt = open(d + 'rehearse.out').read()
m = re.search(r'difference of latitude, north station less south: ([-0-9.]+)"', txt)
say(m is not None and abs(float(m.group(1)) - R['dphi']) <= 0.005, 'the figure printed (%s) is the figure saved (%.4f)' % (m.group(1) if m else '?', R['dphi']))
m = re.search(r'the range told is the wider of the two: ([-0-9.]+)" to ([-0-9.]+)"', txt)
say(m is not None and abs(float(m.group(1)) - J['range_told']['q16']) <= 0.005 and abs(float(m.group(2)) - J['range_told']['q84']) <= 0.005, 'the range printed is the range saved')
print('PASS' if ok else 'FAIL')
