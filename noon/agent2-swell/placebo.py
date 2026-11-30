"""placebo.py : AFTER the sealed sheet, on the blind referee's point 2 ("the rule picks another storm, or any storm").
The sheet's rule for "the storm" is run again with each ridge's arrival time moved by +-6, +-8, ... +-30 days (26 made-up arrivals
a ridge), all else unchanged.  If the rule finds the swell's own storm, the wind at the true time should stand out from the winds at
the made-up times, and the distances' ratios should be tighter at the true time than at the made-up ones.
    python -I placebo.py > placebo.out        (writes placebo-2022.json)"""
import os as _os; HERE = _os.path.dirname(_os.path.abspath(__file__)) + '/'; DATA = _os.environ.get('SWELL_DATA', _os.path.normpath(HERE + '../swell-data') + '/')
import sys, json, numpy as np
sys.path.insert(0, HERE); import score
S = json.load(open(HERE + 'storms-2022.after.json')); SH = [s for s in range(-30, 31, 2) if abs(s) >= 6]; out = []
for o in S:
    pl = []
    for sh in SH:
        c = score.storm(o['station'], o['dir_from'], o['f_c'], o['t_c'] + sh * 86400)
        if c is not None: pl.append({'shift_days': sh, 'U_max': c['U_max'], 'r_storm': c['r_storm'], 'lat': c['lat'], 'lon': c['lon']})
    u = o['storm']['U_max']; rank = 1 + sum(p['U_max'] > u for p in pl)
    out.append({'id': o['id'], 'station': o['station'], 'clear': o['clear'], 'd_R': o['d_R'], 'd_T': o.get('d_T'), 'U_max': u, 'r_storm': o['storm']['r_storm'], 'rank': rank, 'n': len(pl) + 1, 'placebos': pl})
    print('%2d %s %s  U_max %4.1f is number %2d of %2d | r_storm %6.0f, made-up arrivals: median %6.0f (quartiles %6.0f, %6.0f) | d_R/r %.2f, made-up median %.2f' % (o['id'], o['station'], 'clear ' if o['clear'] else 'land  ', u, rank, len(pl) + 1, o['storm']['r_storm'],
          np.median([p['r_storm'] for p in pl]), np.percentile([p['r_storm'] for p in pl], 25), np.percentile([p['r_storm'] for p in pl], 75), o['d_R'] / o['storm']['r_storm'], np.median([o['d_R'] / p['r_storm'] for p in pl])), flush=True)
json.dump(out, open(HERE + 'placebo-2022.json', 'w'), indent=1)
