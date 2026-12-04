"""agent3, 4 Dec 2026.  AFTERWARDS, the box to the south: November year by year for four birds, with the snow
class (and "no entry"), the effort and the half-days held (M2), and the winters on the even foot in three
stretches cut afterwards at the years where the oaks changed foot in the seed collection (2008, 2016).
usage: after_south.py OUT.json     (run in south/)"""
import json, sys
SN = json.load(open('summary-november.json')); SW = json.load(open('summary-winter.json')); out = {}
ev = lambda T, a, b: sum(((T[str(w)] > 0) if w % 2 == 0 else (T[str(w)] < 0)) for w in range(a, b + 1))
stp = lambda T, a, b: sum((1 if w % 2 == 0 else -1) * T[str(w)] for w in range(a, b + 1)) / (b - a + 1)
print('November, standing by winter (points of 100 checklists; e marks a winter beginning in an even year):')
for b in ('northern cardinal', 'red-bellied woodpecker', 'blue jay', 'tufted titmouse'):
    T = SN['birds'][b]['M2']['standing']; print('  %-22s' % b + ' '.join('%s%+.0f' % (str(w)[2:] + ('e' if w % 2 == 0 else ''), T[str(w)]) for w in range(1995, 2023)))
    out[b] = {'november': {'%d-%d' % (a, c): [ev(T, a, c), c - a + 1, stp(T, a, c)] for a, c in ((1997, 2007), (2008, 2015), (2016, 2022), (1997, 2022))}}
    Tw = SW['birds'][b]['M2']['standing']; out[b]['winter'] = {'%d-%d' % (a, c): [ev(Tw, a, c), c - a + 1, stp(Tw, a, c)] for a, c in ((1997, 2007), (2008, 2015), (2016, 2022), (1997, 2022))}
    print('     November, on the even foot: ' + '; '.join('%s: %d of %d (step %+.2f)' % (k.replace('-', ' to '), v[0], v[1], v[2]) for k, v in out[b]['november'].items()))
    print('     December to February:      ' + '; '.join('%s: %d of %d (step %+.2f)' % (k.replace('-', ' to '), v[0], v[1], v[2]) for k, v in out[b]['winter'].items()))
json.dump(out, open(sys.argv[1], 'w'), indent=1)
