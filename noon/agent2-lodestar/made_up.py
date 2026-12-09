"""made_up.py -- the ruler for score.py: made-up books and a made-up sky, each case built so that ONE line must come out one way; the
case prints only that line and whether the scorer said what the case was built to make it say.  No real book and no real year's sky."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import score

def sky_of(pairs): return lambda y: dict(pairs).get(int(y), 300.0 - 0.3 * (int(y) - 1400))          # a straight made-up sky: 300 minutes in 1400, 0.3 less a year
def book(i, year, minutes): return dict(id='M%02d' % i, year=year, author='nobody', title='made up', minutes=minutes, kind='distance', quote='-')
def books(*ym): return [book(i, y, m) for i, (y, m) in enumerate(ym)]
S = sky_of([])          # 1500: 270; 1600: 240; 1650: 225; 1700: 210
on = lambda y, d: (y, round(300.0 - 0.3 * (y - 1400) + d))          # a book of year y that states the made-up sky plus d minutes
CASES = [
 (1, 'HELD', books(), sky_of([(1500, 205.0)])), (1, 'FAILED', books(), sky_of([(1500, 211.0)])), (1, 'FAILED', books(), sky_of([(1500, 199.9)])),
 (2, 'HELD', books(), sky_of([(1600, 170.0)])), (2, 'FAILED', books(), sky_of([(1600, 164.0)])), (2, 'FAILED', books(), sky_of([(1600, 178.5)])),
 (3, 'HELD', books(*[on(1550 + 10 * k, 0) for k in range(8)]), S), (3, 'FAILED', books(*[on(1550 + 10 * k, 0) for k in range(7)]), S),
 (3, 'FAILED', books(*[on(1550 + 10 * k, 0) for k in range(7)]) + [dict(book(9, 1640, None), kind='-')], S),
 (4, 'HELD', books((1560, 210), (1570, 249), (1580, 180), (1590, 100), (1700, 0)), S), (4, 'FAILED', books((1560, 210), (1570, 209), (1580, 180), (1700, 300)), S), (4, 'NO VERDICT', books((1560, 210), (1600, 210), (1610, 210)), S),
 (5, 'HELD', books(on(1550, 11), on(1560, 11), on(1570, 11), on(1580, 0), on(1590, -30)), S), (5, 'FAILED', books(on(1550, 11), on(1560, 11), on(1570, 10), on(1580, 0)), S), (5, 'NO VERDICT', books(on(1550, 30), on(1560, 30), on(1570, 30)), S),
 (6, 'HELD', books(on(1550, -10), on(1560, 0), on(1570, 40), on(1580, 5)), S), (6, 'FAILED', books(on(1550, -11), on(1560, 0), on(1570, 40), on(1580, 5)), S),
 (7, 'HELD', books(on(1550, 0), on(1560, 0), on(1650, 21), on(1660, -50)), S), (7, 'FAILED', books(on(1550, 90), on(1560, 90), on(1649, 90), on(1650, 20), on(1700, 0)), S), (7, 'NO VERDICT', books(on(1550, 90), on(1560, 90), on(1649, 90), on(1600, 0)), S),
 (8, 'HELD', books(on(1550, 15), on(1560, 15), on(1570, 90), on(1580, -90), on(1590, 14)), S), (8, 'FAILED', books(on(1550, 14), on(1560, 14), on(1570, 90), on(1580, -90), on(1590, 14)), S),
 (9, 'HELD', books(on(1550, 40), on(1585, 10), on(1560, 30), on(1700, 0)), S), (9, 'FAILED', books(on(1550, 40), on(1584, 9), on(1600, 0), on(1700, 0)), S), (9, 'FAILED', books(on(1550, 40), on(1611, -10), on(1600, 11), on(1700, 12)), S), (9, 'FAILED', books(on(1550, 40), on(1560, 40), on(1600, 11), on(1700, 12)), S),
]
bad = 0
for n, (k, want, bs, sky) in enumerate(CASES, 1):
    got = [(kk, v, w) for kk, v, w in score.lines(bs, sky) if kk == k]; assert len(got) == 1
    ok = got[0][1] == want; bad += not ok
    print('case %2d, line %d, built to come out %-10s: the scorer says %-10s %s | %s' % (n, k, want, got[0][1], 'as built' if ok else 'NOT AS BUILT', got[0][2]))
# the tally and the Brier on a made-up set of verdicts
ls = [(1, 'HELD', ''), (2, 'FAILED', ''), (3, 'NO VERDICT', ''), (4, 'HELD', '')]
held, failed, none, brier, flat, bmean = score.tally(ls); o1, o2, o4 = score.ODDS[1], score.ODDS[2], score.ODDS[4]; want = (((o1 - 1) ** 2 + o2 ** 2 + (o4 - 1) ** 2) / 3); mean = (o1 + o2 + o4) / 3; wantm = ((mean - 1) ** 2 + mean ** 2 + (mean - 1) ** 2) / 3
ok = (held, failed, none) == (2, 1, 1) and abs(brier - want) < 1e-12 and abs(bmean - wantm) < 1e-12 and flat == 0.25; bad += not ok
print('the tally and the Brier on four made-up verdicts: %s (%d held, %d failed, %d no verdict; Brier %.4f, by hand %.4f)' % ('as built' if ok else 'NOT AS BUILT', held, failed, none, brier, want))
print('RULER: %d cases and the tally; %d not as built' % (len(CASES), bad))
