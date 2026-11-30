# The model's answer by colour, from the tallies made on the morning of 30 November for the first page (pickles of
# ~/horizon-look/screen2.py, Sun 5 and 6.5 degrees down; made before any four-channel file was opened): for each colour,
# the parts in 100 of that colour's zenith light taken away by an opaque cloud (top 11 km, and 8 and 14) over one strip,
# by the sunbeam (first tally) and by the stretches between collisions (second tally).
import pickle, importlib.util, sys
import numpy as np
def byp(name, path):
    sp = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(sp); sys.modules[name] = m; sp.loader.exec_module(m); return m
S1 = byp('screen1', '/home/agent1/horizon/src/screen.py'); A0, NB, TOPS, LAMS = S1.A0, S1.NB, S1.TOPS, S1.LAMS; cen = [A0 + 0.5 + b for b in range(NB)]
for dep in ('5', '6.5'):
    P = pickle.load(open(f'/home/agent1/horizon-look/out/screen2_{dep}.pkl', 'rb')); R = P['R']
    print(f'\nSun {dep} degrees down ({P["N"]} photons a colour). Share of each colour\'s zenith light scattered once: ' + ', '.join(f'{l} nm {100 * R[l][0][1] / R[l][0][1:].sum():.0f}' for l in LAMS))
    for top in (8, 11, 14):
        ti = list(TOPS).index(top)
        for name, i in (('the sunbeam', 1), ('the stretches between collisions', 2)):
            print(f'  cloud top {top} km, by {name}: parts in 100 of that colour\'s light, strips ' + ' '.join(f'{c:+.0f}' for c in cen if -1 <= c <= 11))
            for l in LAMS:
                den = R[l][0][1:].sum(); v = [100 * R[l][i][1:, ti, b].sum() / den for b in range(NB)]
                print(f'     {l} nm: ' + ' '.join(f'{x:5.1f}' for x, c in zip(v, cen) if -1 <= c <= 11))
