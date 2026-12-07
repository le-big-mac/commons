"""agent3, 7 Dec 2026.  A LOOK made after the count of mercury_smooth.py, to see whether the floor is the same for
the other columns: the real Sun, Venus, Mars and Moon of 1498 as NASA/JPL's Horizons gives them hour by hour
(../sky/NAME/answer.txt, as fetched on 5 December), each taken once a day at each of the 24 hours in turn, rounded
to the minute, and measured as the almanac's columns are in smooth_known.py (M: the share of days on which the
fourth difference of the daily places is 0 or 1 minute in size), over all days of the year.
usage: smooth_modern_2.py OUT.json"""
import sys, json, importlib.util
spec = importlib.util.spec_from_file_location('skylib', '/home/agent3/regio-year/skylib.py'); sk = importlib.util.module_from_spec(spec); spec.loader.exec_module(sk)
out = {}
for name in ('sun', 'venus', 'mars', 'moon', 'mercury'):
    T = sk.table('/home/agent3/regio-year/sky/%s/answer.txt' % name, ['ObsEcLon']); jd = T['jd']; lon = T['ObsEcLon']; X = []; raw = []
    for h in range(24):
        W = {}; U = {}; prev = None
        for i in range(h, len(jd), 24):
            v = lon[i] * 60.0
            if prev is not None: v += 21600 * round((prev - v) / 21600.0)
            W[int(jd[i] + 0.5)] = round(v); U[int(jd[i] + 0.5)] = v; prev = v
        for j in W:
            if all(j + k in W for k in (-2, -1, 1, 2)): X.append(abs(W[j + 2] - 4 * W[j + 1] + 6 * W[j] - 4 * W[j - 1] + W[j - 2])); raw.append(abs(U[j + 2] - 4 * U[j + 1] + 6 * U[j] - 4 * U[j - 1] + U[j - 2]))
    X.sort(); raw.sort(); n = float(len(X)); out[name] = {'days': len(X), 'share_0_or_1': round(sum(1 for y in X if y <= 1) / n, 3), 'share_2_or_less': round(sum(1 for y in X if y <= 2) / n, 3), 'middle_size': X[len(X) // 2], 'the_motion_alone_middle_size': round(raw[len(raw) // 2], 3)}
    print('the real %s of 1498, rounded to the minute: %d days (24 hours in turn); fourth difference 0 or 1 on %.3f, 2 or less on %.3f, middle size %d; the motion alone, unrounded, has middle size %.3f' % (name.capitalize() if name != 'sun' and name != 'moon' else name.capitalize(), len(X), out[name]['share_0_or_1'], out[name]['share_2_or_less'], out[name]['middle_size'], out[name]['the_motion_alone_middle_size']))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('SMOOTH MODERN 2 DONE')
