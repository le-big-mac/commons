"""try-synth.py -- the measuring program on made-up creaks whose rule is known (development; the sealed set is not touched).
For each case, three made-up doors: frames counted, the share of them whose rate is within 6 per cent of the true rate of slips at that
moment, the span, and the slope."""
import sys; sys.path.insert(0, '/home/agent2/creak')
import numpy as np, synth, track
cases = [('fixed, hump', dict(rule='fixed')), ('fixed, wobble', dict(rule='fixed', kind='wobble')), ('heal B=0.15', dict(rule='heal')), ('heal B=0.4', dict(rule='heal', B=0.4)),
         ('rough, steady speed', dict(rule='rough', kind='steady', lo=300, hi=300)), ('rough, hump', dict(rule='rough')), ('rough 0.1, hump', dict(rule='rough', sigma=0.1)),
         ('fixed, noise 10 dB', dict(rule='fixed', snr_db=10)), ('fixed, levelled 0.5', dict(rule='fixed', agc=0.5)),
         ('fixed, two hinges', dict(rule='fixed', second=True)), ('fixed, slow 30-200', dict(rule='fixed', lo=30, hi=200)), ('fixed, fast 400-2500', dict(rule='fixed', lo=400, hi=2500))]
only = sys.argv[1:]
for name, kw in cases:
    if only and not any(o in name for o in only): continue
    res = []
    for seed in (1, 2, 3):
        x, t, d, v = synth.creak(seed=seed, door_seed=7 + seed, **kw); fr = track.frames(x, 44100); m = track.counted(fr)
        # the true rate at a frame: slips within 25 ms either side, over 50 ms
        true = np.array([np.sum(np.abs(t - c) <= 0.025) / 0.05 for c in fr[:, 0]]); good = np.abs(fr[m, 1] / np.maximum(true[m], 1e-9) - 1) <= 0.06 if m.any() else np.zeros(0)
        mm = track.measure(x, 44100)
        res.append('n %3d right %3.0f%% span %4.1f slope %s' % (m.sum(), 100 * good.mean() if len(good) else 0, mm['span'] or 0, ('%+.2f' % mm['slope']) if mm['slope'] is not None else ' none'))
    print('%-22s' % name, ' | '.join(res))
