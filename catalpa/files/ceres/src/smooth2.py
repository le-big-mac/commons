#!/usr/bin/env python3
# The rows where the print disagrees with itself (the longitude or latitude it prints does not follow from the right ascension and declination
# it prints): which of the two lies nearer the smooth curve? No orbit: the same fifth-degree polynomials as smooth.py, fitted to the figures
# that enter the fit. For each such row: the printed figure's distance from the curve, and that of the figure the printed longitude (for a
# right ascension) or latitude (for a declination) implies. Asked for by the three fresh readers of the sheet's first draft.
import os, sys, math, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, obs
O = obs.load(); t = np.array([o['t'] for o in O]); x = (t - t.mean()) / 20.0; ra = np.array([o['ra'] for o in O]); de = np.array([o['dec'] for o in O]); cd = np.cos(np.radians(de))
ua = np.array([o['mark'] != '::' for o in O]); ud = np.array([not o['est'] for o in O]); ca = np.polyfit(x[ua], ra[ua], 5); cdp = np.polyfit(x[ud], de[ud], 5)
imp = {}
for l in open(os.path.expanduser('~/ceres/out/implied.out')):
    m = re.match(r'(\d{4}-\d\d-\d\d): RA read .*?\(\s*([-+][\d.]+) sec\)(?:; Dec read .*?\(\s*([-+][\d.]+) sec\))?', l)
    if m: imp[m.group(1)] = (float(m.group(2)), float(m.group(3)) if m.group(3) else None)
open_cells = {}
for l in open(os.path.expanduser('~/ceres/out/compare-reader.out')):
    m = re.match(r'reader unsure (\d{4}-\d\d-\d\d) (\w+)', l)
    if m: open_cells.setdefault(m.group(1), []).append(m.group(2))
print('row          figure   printed, off the curve   implied by the print\'s own longitude or latitude, off the curve   nearer   enters the fit   cells the second reader left open')
for i, o in enumerate(O):
    da, dd = imp.get(o['date'], (None, None))
    for name, dv, off, use in (('RA ', da, (ra[i] - np.polyval(ca, x[i])) * 3600 * cd[i], ua[i]), ('Dec', dd, (de[i] - np.polyval(cdp, x[i])) * 3600, ud[i])):
        if dv is None or abs(dv) < 2.5: continue
        alt = off + dv * (cd[i] if name == 'RA ' else 1.0)
        print(f"{o['date']}   {name}      {off:+7.1f}                  {alt:+7.1f}                                                    {'printed' if abs(off) < abs(alt) else 'IMPLIED'}   {'yes' if use else 'no (left out)'}      {', '.join(open_cells.get(o['date'], [])) or '-'}")
print('second reader\'s open cells, by row:', '; '.join(f'{k}: {", ".join(v)}' for k, v in sorted(open_cells.items())))
