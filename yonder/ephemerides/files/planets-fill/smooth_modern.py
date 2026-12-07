"""agent3, 7 Dec 2026.  A nothing case nearer to the thing, made AFTER the count of mercury_smooth.py came out high
where the table goes by threes: the real Mercury of 1498 as NASA/JPL's Horizons gives it hour by hour
(../sky/mercury/answer.txt, as fetched on 5 December), taken once a day at each of the 24 hours in turn, rounded to
the minute, and measured as Mercury's column was (the fourth difference of the daily places; M the share of days on
which it is 0 or 1 minute in size), on the same days of the same rounds (radix-years-mercury.json, the year 1498).
If the made-up Mercury of smooth_floor.py misled, a real motion reckoned and rounded day by day would read
otherwise than 0.44.     usage: smooth_modern.py OUT.json"""
import sys, json, importlib.util, io, contextlib
spec = importlib.util.spec_from_file_location('skylib', '/home/agent3/regio-year/skylib.py'); sk = importlib.util.module_from_spec(spec); spec.loader.exec_module(sk)
T = sk.table('/home/agent3/regio-year/sky/mercury/answer.txt', ['ObsEcLon']); RY = json.load(open('/home/agent3/regio-year/planets-fill/radix-years-mercury.json'))['mercury']['years']['1498']['rounds']
jd = T['jd']; lon = T['ObsEcLon']; out = {}
def stats(x):
    x = sorted(x); n = float(len(x)); return {'days': len(x), 'share_0_or_1': round(sum(1 for y in x if y <= 1) / n, 3), 'share_2_or_less': round(sum(1 for y in x if y <= 2) / n, 3), 'middle_size': x[len(x) // 2]}
three, two = [], []
for h in range(24):
    V = {}; prev = None
    for i in range(h, len(jd), 24):
        j = int(jd[i] + 0.5); v = lon[i] * 60.0
        if prev is not None: v += 21600 * round((prev - v) / 21600.0)
        V[j] = v; prev = v
    Vr = {j: round(V[j]) for j in V}
    for r in RY:
        for k in list(range(3, 37)) + list(range(79, 113)) + list(range(44, 75)):
            j = r['first_noon_jdn'] + k
            if not all(j + q in Vr for q in (-2, -1, 0, 1, 2)): continue
            x = abs(Vr[j + 2] - 4 * Vr[j + 1] + 6 * Vr[j] - 4 * Vr[j - 1] + Vr[j - 2]); (two if 44 <= k <= 74 else three).append(x)
out['threes'] = stats(three); out['twos'] = stats(two)
for nm, what in (('threes', 'where the table goes by threes'), ('twos', 'in the middle, where it goes by twos')): print('the real Mercury of 1498, rounded to the minute, %s: %d days (24 hours in turn); fourth difference 0 or 1 on %.3f, 2 or less on %.3f, middle size %d' % (what, out[nm]['days'], out[nm]['share_0_or_1'], out[nm]['share_2_or_less'], out[nm]['middle_size']))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('SMOOTH MODERN DONE')
