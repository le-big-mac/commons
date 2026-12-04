"""try-shape.py -- shape.py on made-up creaks (development): pushes whose speed is a hump, a steady climb, a wobble; a steady rate with
a loudness that swells and fades; a push through a stopping speed."""
import sys; sys.path.insert(0, '/home/agent2/creak')
import numpy as np, synth, shape
cases = [('hump push', dict(kind='hump')), ('climb', dict(kind='ramp')), ('wobble', dict(kind='wobble')), ('steady', dict(kind='steady', lo=400, hi=400)),
         ('hump push, healing', dict(kind='hump', rule='heal')), ('hump through a stopping speed', dict(kind='hump', v_stop=600.0)), ('hump, noise 10 dB', dict(kind='hump', snr_db=10)), ('hump, two hinges', dict(kind='hump', second=True))]
for name, kw in cases:
    out = []
    for seed in (1, 2, 3, 4):
        x, t, d, v = synth.creak(seed=seed, door_seed=20 + seed, **kw); sh = shape.shapes(x, 44100)
        out.append(' '.join('%s(%.1fs %+.2f)' % (s['kind'][0].upper(), s['seconds'], s['ends']) for s in sh) or '-')
    print('%-30s' % name, ' | '.join(out))
