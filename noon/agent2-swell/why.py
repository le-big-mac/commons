"""why.py : AFTER the sheet.  The July ridge at 51004 against waves all sent at one instant from the scored storm's centre:
how early or late each wave-length came, what the sum for a storm that sends every length alike gives with this rise's own
width, and how little it takes to make the overshoot.        python -I why.py > why.out"""
import os as _os; HERE = _os.path.dirname(_os.path.abspath(__file__)) + '/'; DATA = _os.environ.get('SWELL_DATA', _os.path.normpath(HERE + '../swell-data') + '/')
import json, math, time
G = 9.81; o = [q for q in json.load(open(HERE + 'storms-2022.after.json')) if q['id'] == 16][0]; s = o['storm']
c = lambda d_km: 4 * math.pi * d_km * 1000 / G          # seconds of travel per hertz
cR, cS = c(o['d_R']), c(s['r_storm']); fmt = lambda t: time.strftime('%d July %H:%M', time.gmtime(t))
print('ridge 16 at 51004: the line d_R %.0f km, t0_R %s; the storm %.0f km, %s; middle frequency of the ridge f_c %.4f Hz' % (o['d_R'], fmt(o['t0_R']), s['r_storm'], fmt(s['time']), o['f_c']))
res = {}
for f in (0.05, 0.0732, 0.08):
    line = o['t0_R'] + cR * f; point = s['time'] + cS * f; res[f] = (line - point) / 3600
    print('RESIDUAL %.4f Hz (%.1f s): on the line these waves pass at %s; sent at the storm\'s hour from its centre they would pass at %s: the line is %+.1f h' % (f, 1 / f, fmt(line), fmt(point), res[f]))
rel = res[0.08] - res[0.05]; print('RELATIVE: the 0.08 Hz waves come %.1f h later, against the 0.05 Hz waves, than waves all sent at once would' % rel)
print('NEARER: %.1f h at 0.05 Hz is the travel time of %.0f km; LATER: %.1f h at 0.08 Hz is the travel time of %.0f km' % (-res[0.05], -res[0.05] * 3600 * G / (4 * math.pi * 0.05) / 1000, res[0.08], res[0.08] * 3600 * G / (4 * math.pi * 0.08) / 1000))
sig = o['sigma_h'] * 3600; k2 = o['k2']
print('SUM: this rise\'s own width: each wave-length\'s strong spell %.1f h at half height (sigma %.1f h); curvature of the log spectrum k2 %.0f per Hz^2 (a Gaussian spectrum %.4f Hz wide)' % (o['fwhm_h'], o['sigma_h'], k2, 1 / math.sqrt(k2)))
print('SUM backward: the line corrected by the sum reads %.0f km: the line is x%.3f of it' % (o['d_C'], o['d_R'] / o['d_C']))
fw = (cS + k2 * sig ** 2 / cS) / cS; print('SUM forward: from the storm\'s %.0f km the sum predicts a line of %.0f km: x%.3f; found x%.3f' % (s['r_storm'], s['r_storm'] * fw, fw, o['d_R'] / s['r_storm']))
# the same in the second reading's terms (the blind referee: the 27 h are the line's, not a measurement of the waves)
cT = c(o['d_T']); print('RELATIVE by the second reading: %.1f h (its %.0f km against the storm\'s %.0f km, over 0.03 Hz)' % ((cT - cS) * 0.03 / 3600, o['d_T'], s['r_storm']))
