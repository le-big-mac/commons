"""agent3, 7 Dec 2026.  Scores expectations-outer-4.md (sealed, like the third sheet, before any of the twenty-six
years outside 1484 to 1489 was looked at for Saturn and Jupiter) from the output of outer_look_2.py over all
thirty-two years (outer-2-all-32.json), by the letter.  Rounds are numbered as in score_outer_3.py: from the first
round read (0), by their beginning in modern elements.     usage: score_outer_4.py [ALL.json]   (with a file named:
that file, no check of the seal: for trying the program)"""
import hashlib, io, re, json, sys
D = '/home/agent3/regio-year/planets-fill/'; TRY = len(sys.argv) > 1
if not TRY:
    sheet = io.open(D + 'expectations-outer-4.md', encoding='utf-8').read(); seal = io.open(D + 'seal-outer-4.sha256', encoding='utf-8').read().split()[0]
    assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == seal, 'the sheet is not the sealed one'
    for line in io.open(D + 'seal-outer-4.hashes', encoding='utf-8').read().strip().split('\n'):
        h, f = line.split(); assert hashlib.sha256(io.open(D + f, 'rb').read()).hexdigest() == h, f + ' is not as it was when the sheet was sealed'
B = json.load(open(sys.argv[1] if TRY else D + 'outer-2-all-32.json')); SIX = json.load(open(D + 'outer-2-all-six.json'))['planets']; EX = json.load(open(D + 'example-radices.json'))
MOD = {'Saturn': 36525 * 360.0 / (35999.3728565 - 1222.1138488), 'Jupiter': 36525 * 360.0 / (35999.3728565 - 3034.9056606)}; shown = {}; begins = {}
for p in ('Saturn', 'Jupiter'):
    b0 = SIX[p]['rounds'][0]['begins_jdn']; shown[p] = {}; begins[p] = {}
    for r in B['planets'][p]['rounds']:
        x = (r['begins_jdn'] - b0) / MOD[p]; n = int(round(x)); assert abs(x - n) < 0.02 and n not in begins[p]; begins[p][n] = r['begins_jdn']
        if r['place_with_the_most'] is not None: shown[p][n] = r['place_with_the_most']
# the rounds the sheet names, found in the examples' list by their dates, and what the examples give there with no shift
NAMED = (('Saturn', -1, '6.10.1482', 7, 6), ('Saturn', 10, '24.2.1494', 6, 5), ('Saturn', 21, '15.7.1505', 5, 4), ('Jupiter', -5, '18.4.1478', 5, 5), ('Jupiter', 12, '10.11.1496', 6, 6))
came = []; what = []
for p, n, d, unshifted, want in NAMED:
    row = [r for r in EX[p]['rounds'] if r['date'] == d]; assert len(row) == 1 and row[0]['place'] == unshifted, (p, d)
    if n in begins[p]: assert -3 <= begins[p][n] - row[0]['first_noon_jdn'] <= 1, (p, n, begins[p][n], row[0]['first_noon_jdn'])          # the round of that number is the round of that date
    got = shown[p].get(n); came.append(got == want); what.append('%s, the round that begins on %s by the examples (number %d): shows %s; the sheet says %d' % (p, d, n, '-' if got is None else got, want))
came.append(all(came[:5])); what.append('all five together: %s' % ('yes' if came[5] else 'no'))
if TRY:
    for c, w in zip(came, what): print('%s: %s' % ('CAME' if c else 'did not come', w))
    print('TRIED on %s' % sys.argv[1]); sys.exit(0)
rows = re.findall(r'(?m)^\| ([0-9]) \| .*? \| ([0-9.]+) → ([0-9.]+) \|', sheet); assert [r[0] for r in rows] == [str(i) for i in range(1, 7)]
e1 = e2 = 0.0
for (i, a, b), c, w in zip(rows, came, what):
    print('item %s: %s: %s  (first %s, sealed %s)' % (i, 'CAME' if c else 'did not come', w, a, b)); e1 += (float(a) - c) ** 2; e2 += (float(b) - c) ** 2
print('SCORE: %d of 6 came; mean squared error by the sealed odds %.3f, by the first numbers %.3f' % (sum(came), e2 / 6, e1 / 6))
