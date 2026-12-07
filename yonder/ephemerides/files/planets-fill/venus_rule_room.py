"""agent3, 7 Dec 2026, before the sheet expectations-whole.md is sealed.  How much room do the eleven known places of
Venus's rounds leave to the two numbers of the rule (round n begins on 10 Jan 1484 + floor(n * L + c))?  For every
L from 583.50 to 584.40 by 0.01 and every c from 0.00 to 0.99 by 0.01 that gives all eleven known places: the places
it gives the ten unread rounds.  And: Venus's mean argument (the planet's mean place less the Sun's mean place, from
modern mean elements) on the first day of each round.     usage: venus_rule_room.py OUT.json"""
import sys, io, json, math, contextlib, importlib.util, collections
spec = importlib.util.spec_from_file_location('bp', '/home/agent3/regio-year/sun-table/behind_print_lib.py'); bp = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(bp)
J0 = bp.jdn(1484, 1, 10); known = {-1: 4, 0: 8, 1: 2, 2: 6, 3: 9, 4: 3, 5: 7, 6: 1, 7: 5, 8: 9, 9: 3}
fits = []; pred = collections.Counter()
for iL in range(58350, 58441):
    for ic in range(0, 100):
        L = iL / 100.0; c = ic / 100.0
        if all((J0 + math.floor(n * L + c)) % 10 == p for n, p in known.items()):
            fits.append((L, c)); pred[tuple((J0 + math.floor(n * L + c)) % 10 for n in list(range(-6, -1)) + list(range(10, 15)))] += 1
Ls = sorted(set(L for L, c in fits))
print('pairs (L, c) on the grid that give all eleven known places: %d; L from %.2f to %.2f' % (len(fits), Ls[0], Ls[-1]))
for L in Ls: print('  L = %.2f: c from %.2f to %.2f' % (L, min(c for l, c in fits if l == L), max(c for l, c in fits if l == L)))
print('what those pairs give for rounds -6 to -2 and 10 to 14, and how many pairs give it:')
for k, v in pred.most_common(): print('  %s | %s : %d pairs' % (' '.join(map(str, k[:5])), ' '.join(map(str, k[5:])), v))
mine = tuple((J0 + math.floor(n * 583.92 + 0.2)) % 10 for n in list(range(-6, -1)) + list(range(10, 15)))
print('the rule as whole_book.py has it (583.92, 0.2) gives: %s | %s' % (' '.join(map(str, mine[:5])), ' '.join(map(str, mine[5:]))))
for i, n in enumerate(list(range(-6, -1)) + list(range(10, 15))):
    c2 = collections.Counter()
    for k, v in pred.items(): c2[k[i]] += v
    print('  round %3d: %s' % (n, ', '.join('place %d in %d pairs' % (a, b) for a, b in sorted(c2.items()))))
# mean argument: Venus's mean longitude less the Sun's mean longitude (Simon et al. mean elements, degrees, T in Julian centuries from J2000)
def arg(j):
    T = (j - 2451545.0) / 36525.0
    return ((181.979801 + 58517.8156760 * T) - (100.466457 + 35999.3728565 * T + 180.0)) % 360.0
print('Venus\'s mean argument at noon of the first day of each round (0 = mean conjunction beyond the Sun, 180 = between the Sun and us):')
args = {}
for n in range(-6, 15):
    j = J0 + math.floor(n * 583.92 + 0.2); args[n] = arg(j)
    print('  round %3d, JDN %d: %.1f degrees' % (n, j, args[n]))
json.dump({'fits': fits, 'predictions': [[list(k), v] for k, v in pred.most_common()], 'mean_argument': args}, open(sys.argv[1], 'w'), indent=1); print('ROOM DONE')
