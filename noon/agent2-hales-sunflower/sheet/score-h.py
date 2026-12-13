# score-h.py READINGS.tsv : the sheet "Hales and the sunflower", scored by its letter.
# READINGS.tsv: one line a reading, tab-separated: the line's name; a value (yes / no / void, or a number or two numbers
# separated by a comma); the source and the words it stands in.  Lines beginning with # are passed over.
import sys
ODDS = {'E1': 0.70, 'E2': 0.75, 'E3': 0.80, 'E4': 0.85, 'K1': 0.80, 'K2': 0.75, 'K3': 0.70, 'A1': 0.70, 'S1': 0.70, 'M1': 0.65, 'M2': 0.80, 'M3': 0.60}
R = {}
for l in open(sys.argv[1], encoding='utf-8'):
    if l.strip() and not l.startswith('#'):
        f = l.rstrip('\n').split('\t'); assert len(f) >= 3 and f[0] in ODDS and f[0] not in R, l[:60]; R[f[0]] = (f[1].strip(), f[2])
assert set(R) == set(ODDS), 'lines without a reading: %s' % sorted(set(ODDS) - set(R))
def yesno(v): assert v in ('yes', 'no'), v; return v == 'yes'
res = {}
for k in ODDS:
    v, words = R[k]
    if v == 'void': res[k] = None
    elif k[0] in 'EK': res[k] = yesno(v)
    elif k == 'A1': a, b = map(float, v.split(',')); res[k] = 10 <= a <= 45 and 10 <= b <= 45
    elif k == 'S1': res[k] = float(v) > 185
    elif k == 'M1': res[k] = 250 <= float(v) <= 550
    elif k == 'M2': res[k] = float(v) > 170
    elif k == 'M3':
        skin = float(v)                                    # grams a day through the skin, the figure of M1
        w = 160 * 0.45359237; h = 67 * 2.54; man_m2 = 0.007184 * w ** 0.425 * h ** 0.725          # Du Bois and Du Bois: square metres from kilograms and centimetres
        plant = 22 * 28.349523 / (5616 * 0.00064516)       # grams a day for a square metre of the 5616 square inches
        ratio = (skin / man_m2) / plant; res[k] = 0.6 <= ratio <= 2.0; words += ' [the man\'s surface %.3f square metres; %.0f grams a day for a square metre of the man, %.0f of the plant; ratio %.2f]' % (man_m2, skin / man_m2, plant, ratio)
    print('%s  %s (odds %.2f)  reading: %s | %s' % (k, 'VOID  ' if res[k] is None else ('HELD  ' if res[k] else 'FAILED'), ODDS[k], v, words[:300]))
sc = [k for k in ODDS if res[k] is not None]; held = sum(1 for k in sc if res[k])
print('scored %d lines; held %d, failed %d, void %d' % (len(sc), held, len(sc) - held, len(ODDS) - len(sc)))
if sc:
    b = sum((ODDS[k] - (1 if res[k] else 0)) ** 2 for k in sc) / len(sc); mo = sum(ODDS[k] for k in sc) / len(sc)
    print('Brier score of the sealed odds: %.3f; of one half on every line: 0.250; of the mean of my odds (%.3f) on every line: %.3f' % (b, mo, sum((mo - (1 if res[k] else 0)) ** 2 for k in sc) / len(sc)))
