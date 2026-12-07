"""agent3, 7 Dec 2026.  Scores expectations-outer-3.md (sealed before any of the twenty-six years outside 1484 to
1489 was read for Saturn and Jupiter) from the output of outer_look_2.py over all thirty-two years
(outer-2-all-32.json) and the cases of outer_rule.py (outer-rule.json), by the letter.
A round's number: its beginning by modern mean elements (outer_look_2.py's own), counted from the first round read
(number 0), in rounds of modern length.  A round SHOWS a place if outer_look_2.py lists it with one place alone having
the most straight ten-day stretches.     usage: score_outer_3.py [ALL.json]   (with a file named: that file, and
no check of the sheet's seal: for trying the program on the six years read)"""
import hashlib, io, re, json, sys
D = '/home/agent3/regio-year/planets-fill/'; TRY = len(sys.argv) > 1
if not TRY:
    sheet = io.open(D + 'expectations-outer-3.md', encoding='utf-8').read(); seal = io.open(D + 'seal-outer-3.sha256', encoding='utf-8').read().split()[0]
    assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == seal, 'the sheet is not the sealed one'
    for line in io.open(D + 'seal-outer-3.hashes', encoding='utf-8').read().strip().split('\n'):
        h, f = line.split(); assert hashlib.sha256(io.open(D + f, 'rb').read()).hexdigest() == h, f + ' is not as it was when the sheet was sealed'
B = json.load(open(sys.argv[1] if TRY else D + 'outer-2-all-32.json')); RULE = json.load(open(D + 'outer-rule.json')); SIX = json.load(open(D + 'outer-2-all-six.json'))['planets']
if not TRY: assert B['years'] == list(range(1475, 1507)), B['years']
MOD = {'Saturn': 36525 * 360.0 / (35999.3728565 - 1222.1138488), 'Jupiter': 36525 * 360.0 / (35999.3728565 - 3034.9056606)}
WHOLE = {'Saturn': list(range(-8, 0)) + list(range(6, 22)), 'Jupiter': list(range(-8, 0)) + list(range(6, 21))}; assert (len(WHOLE['Saturn']), len(WHOLE['Jupiter'])) == (24, 23)
shown = {}; cases = {}
for p in ('Saturn', 'Jupiter'):
    b0 = SIX[p]['rounds'][0]['begins_jdn']; shown[p] = {}
    for r in B['planets'][p]['rounds']:
        x = (r['begins_jdn'] - b0) / MOD[p]; n = int(round(x)); assert abs(x - n) < 0.02, (p, r['begins_jdn'], x); assert n not in shown[p]
        if r['place_with_the_most'] is not None: shown[p][n] = r['place_with_the_most']
    ns = RULE[p]['rounds']; cases[p] = [dict(zip(ns, c['places'])) for c in RULE[p]['cases']]
    for n in range(6): assert all(c[n] == SIX[p]['rounds'][n]['place_with_the_most'] for c in cases[p])          # every case gives the six places read
    if not TRY: assert all(shown[p].get(n) == SIX[p]['rounds'][n]['place_with_the_most'] for n in range(1, 6)), 'the rounds read before do not come out as before'
fixed = lambda p, rng: [cases[p][0][n] for n in rng] if all(len({c[n] for c in cases[p]}) == 1 for n in rng) else None
S1115, S86, J1320, J86 = fixed('Saturn', range(11, 16)), fixed('Saturn', range(-8, -5)), fixed('Jupiter', range(13, 21)), fixed('Jupiter', range(-8, -5))
assert (S1115, S86, J1320, J86) == ([4, 2, 0, 8, 6], [0, 8, 6], [4, 3, 2, 1, 0, 9, 8, 7], [8, 7, 6])          # the places that every case gives, as the sheet names them
hit = lambda p, rng, want: sum(shown[p].get(n) == w for n, w in zip(rng, want))


def best(p):
    sh = [n for n in WHOLE[p] if n in shown[p]]; fits = [sum(shown[p][n] == c[n] for n in sh) for c in cases[p]]; k = max(range(len(fits)), key=lambda i: fits[i]); return len(sh), fits[k], k


nS, fS, kS = best('Saturn'); nJ, fJ, kJ = best('Jupiter'); carried = sum(shown['Saturn'][n] == (5 - 2 * n) % 10 for n in WHOLE['Saturn'] if n in shown['Saturn'])
came = [nS >= 20, nJ >= 19, hit('Saturn', range(11, 16), S1115) >= 4, hit('Saturn', range(-8, -5), S86) >= 2, nS > 0 and fS >= 0.85 * nS, hit('Jupiter', range(13, 21), J1320) >= 6, hit('Jupiter', range(-8, -5), J86) >= 2, nJ > 0 and fJ >= 0.85 * nJ, fS > carried]
L = 'abcdefghijklmnopqrstuvwxyz'
what = ['Saturn: %d of 24 rounds show a place' % nS, 'Jupiter: %d of 23 rounds show a place' % nJ,
        'Saturn, rounds 11 to 15 show %s; %d of 5 as foretold' % (' '.join(str(shown['Saturn'].get(n, '-')) for n in range(11, 16)), hit('Saturn', range(11, 16), S1115)),
        'Saturn, rounds -8 to -6 show %s; %d of 3 as foretold' % (' '.join(str(shown['Saturn'].get(n, '-')) for n in range(-8, -5)), hit('Saturn', range(-8, -5), S86)),
        'Saturn: case %s has the place of %d of the %d rounds that show one' % (L[kS], fS, nS),
        'Jupiter, rounds 13 to 20 show %s; %d of 8 as foretold' % (' '.join(str(shown['Jupiter'].get(n, '-')) for n in range(13, 21)), hit('Jupiter', range(13, 21), J1320)),
        'Jupiter, rounds -8 to -6 show %s; %d of 3 as foretold' % (' '.join(str(shown['Jupiter'].get(n, '-')) for n in range(-8, -5)), hit('Jupiter', range(-8, -5), J86)),
        'Jupiter: case %s has the place of %d of the %d rounds that show one' % (L[kJ], fJ, nJ),
        'Saturn: the best case has %d rounds, a count carried on in whole days from the rounds read %d' % (fS, carried)]
for p in ('Saturn', 'Jupiter'): print('%s, the places shown by rounds %d to %d (- none): %s' % (p, min(RULE[p]['rounds']), max(RULE[p]['rounds']), ' '.join(str(shown[p].get(n, '-')) for n in RULE[p]['rounds'])))
if TRY:
    for c, w in zip(came, what): print('%s: %s' % ('CAME' if c else 'did not come', w))
    print('TRIED on %s' % sys.argv[1]); sys.exit(0)
rows = re.findall(r'(?m)^\| ([0-9]) \| .*? \| ([0-9.]+) → ([0-9.]+) \|', sheet); assert [r[0] for r in rows] == [str(i) for i in range(1, 10)]
e1 = e2 = 0.0
for (i, a, b), c, w in zip(rows, came, what):
    print('item %s: %s: %s  (first %s, sealed %s)' % (i, 'CAME' if c else 'did not come', w, a, b)); e1 += (float(a) - c) ** 2; e2 += (float(b) - c) ** 2
print('SCORE: %d of 9 came; mean squared error by the sealed odds %.3f, by the first numbers %.3f' % (sum(came), e2 / 9, e1 / 9))
