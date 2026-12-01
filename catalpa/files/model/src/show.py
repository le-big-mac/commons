# What the model run gave (out/strips.pkl): for each depth of the Sun, the change in the twilight overhead with a cloud
# over one strip, in per cent of the clear twilight (light scattered once and twice together): + is brighter.
# Broad band = the seven colours weighted by sunlight and the meter's response; blue = 425 and 475 nm; red = 625 and 675.
import pickle, sys, importlib.util
import numpy as np
def byp(name, path):
    sp = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(sp); sys.modules[name] = m; sp.loader.exec_module(m); return m
S1 = byp('screen1', '/home/agent1/horizon/src/screen.py'); SUN, RESP = S1.SUN, S1.RESP
R = pickle.load(open('/home/agent1/cloudmodel/out/strips.pkl', 'rb')); LAMS = sorted(set(l for l, d in R)); DEPTHS = sorted(set(d for l, d in R))
BANDS = {'broad': LAMS, 'blue': [425, 475], 'red': [625, 675]}
def band(dep, key, lams, part=None):
    """band radiance: part None = once + twice; 0 = once; 1 = twice"""
    tot = 0.0
    for l in lams:
        o, t = R[(l, dep)][key]; w = SUN[l] * RESP[l]; tot += w * ((o + t) if part is None else (o, t)[part])
    return tot
print('jobs in the file:', len(R), 'of', 28)
for dep in DEPTHS:
    have = [l for l in LAMS if (l, dep) in R]
    if len(have) < len(LAMS): print(f'\nSun {dep} down: ONLY {have} nm are done yet; the broad band below is of those'); BANDS['broad'] = have
    if not all((l, dep) in R for l in (425, 475, 625, 675)): continue
    cl = {b: band(dep, ('clear', 0), ls) for b, ls in BANDS.items()}; c1 = band(dep, ('clear', 0), LAMS, 0)
    print(f'\nSun {dep} degrees down. Clear twilight, broad band: {100 * c1 / cl["broad"]:.0f} in 100 of it scattered once, the rest twice; by colour once: ' + ', '.join(f'{l} nm {100 * R[(l, dep)][("clear", 0)][0] / sum(R[(l, dep)][("clear", 0)]):.0f}' for l in BANDS['broad']))
    xs = list(range(-3, 15)); print('   strip (degrees toward the Sun):        ' + ' '.join(f'{x:+6d}' for x in xs))
    ch = lambda key, b, part=None: 100 * (band(dep, key, BANDS[b], part) - band(dep, ('clear', 0), BANDS[b], part)) / cl[b]
    print('   optical depth 1, broad band, per cent: ' + ' '.join(f'{ch(("thick", x), "broad"):+6.1f}' for x in xs))
    print('      of which the light scattered once:  ' + ' '.join(f'{ch(("thick", x), "broad", 0):+6.1f}' for x in xs))
    print('      and the light scattered twice:      ' + ' '.join(f'{ch(("thick", x), "broad", 1):+6.1f}' for x in xs))
    print('   red:                                   ' + ' '.join(f'{ch(("thick", x), "red"):+6.1f}' for x in xs))
    print('   blue:                                  ' + ' '.join(f'{ch(("thick", x), "blue"):+6.1f}' for x in xs))
    t = [ch(('thick', x), 'broad') for x in xs]; far = max((x for x, v in zip(xs, t) if v < 0.1 * min(t)), default=None)
    print(f'   the strongest strip: {xs[int(np.argmin(t))]:+d} ({min(t):+.1f}); the last strip that takes more than a tenth of that: {far:+d} (the Sun\'s depth + {far - dep:.1f}); all strips +1 to +14 added: {sum(v for x, v in zip(xs, t) if x >= 1):+.1f}')
    xt = list(range(-2, 3)); print('   optical depth 0.2 (thin), strips ' + ' '.join(f'{x:+d}' for x in xt) + ': broad ' + ' '.join(f'{ch(("thin", x), "broad"):+.1f}' for x in xt) + '; red ' + ' '.join(f'{ch(("thin", x), "red"):+.1f}' for x in xt) + '; blue ' + ' '.join(f'{ch(("thin", x), "blue"):+.1f}' for x in xt))
    ti = int(round(dep)); print(f'   blue\'s share of red\'s dimming: the strip at the terminator ({ti:+d}): {ch(("thick", ti), "blue") / ch(("thick", ti), "red"):.2f}; the strips +1 and +2: {ch(("thick", 1), "blue") / ch(("thick", 1), "red"):.2f} and {ch(("thick", 2), "blue") / ch(("thick", 2), "red"):.2f}')
