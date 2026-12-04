"""made_up_set.py WORLD OUTDIR [N] -- a made-up SET of found recordings (N sources, one take of five seconds each) from a WORLD in which
one rule holds, for running the sheet's scorer BEFORE the real set is opened: which lines tell the worlds apart?

    A  the pitch follows the speed of a push that starts from rest and comes to rest; every slip is as large as every other
    B  the pitch wanders with no regard to the push; the loudness swells and fades with the push
    C  the pitch sits on one note for a whole push (as if a resonance held it); the loudness swells and fades with the push
    D  the pitch follows the speed as in A, but a slip is as large as the wait before it (slips shrink as they come faster)

In every world about a third of the sources have no clear creak at all (knocks and hiss), half the recorders level the loudness to
some degree, and the hiss lies 12 to 35 dB under the creak.  What the worlds do NOT differ in (how many sources are clear, how high
the rates are, how far they glide) is my choice, not a rule's: the lines about those are masked when the scorer runs on these sets."""
import json, os, sys
sys.path.insert(0, '/home/agent2/creak')
import numpy as np, synth, wavio
SR = 44100; DUR = 5.0

def clip(world, rng):
    n = int(DUR * SR); t = np.arange(n) / SR; v = np.zeros(n); env = np.zeros(n); tonal = rng.uniform() < 0.65
    pos = rng.uniform(0.2, 0.8)
    for _ in range(int(rng.integers(1, 4))):
        length = rng.uniform(0.5, 2.0)
        if pos + length > DUR - 0.2: break
        i0, i1 = int(pos * SR), int((pos + length) * SR); u = np.linspace(0, 1, i1 - i0); bell = np.sin(np.pi * u) ** rng.uniform(0.8, 2.0)
        peak = float(np.exp(rng.uniform(np.log(250), np.log(2500)))); low = peak / rng.uniform(3, 8)
        if world in ('A', 'D'): v[i0:i1] = low * (peak / low) ** bell
        elif world == 'B':
            w = 0.5 + 0.3 * np.sin(2 * np.pi * (rng.uniform(0.7, 2.5) * u + rng.uniform())) + 0.2 * np.sin(2 * np.pi * (rng.uniform(2.5, 5) * u + rng.uniform()))
            v[i0:i1] = low * (peak / low) ** np.clip(w, 0, 1)
        elif world == 'C': v[i0:i1] = peak * 0.5 * (1 + rng.uniform(-0.03, 0.03) * u)
        env[i0:i1] = 0.15 + 0.85 * bell if world in ('B', 'C') else 1.0
        pos += length + rng.uniform(0.3, 1.0)
    if not tonal:                                          # no creak: a few knocks and a rumble of irregular slips
        v = v * 0.0; k = rng.integers(2, 7); times = np.sort(rng.uniform(0.3, DUR - 0.3, k)); sizes = rng.lognormal(0, 0.5, k)
        extra_t = np.sort(rng.uniform(0.5, DUR - 0.5, int(rng.integers(20, 200)))); times = np.concatenate([times, extra_t]); sizes = np.concatenate([sizes, 0.2 * rng.lognormal(0, 0.7, len(extra_t))])
    else:
        phase = np.cumsum(v) / SR; kmax = int(phase[-1]); idx = np.searchsorted(phase, np.arange(1, kmax + 1)); times = idx / SR
        sizes = env[np.clip(idx, 0, n - 1)].copy()
        if world == 'D': sizes = sizes * (300.0 / np.maximum(v[np.clip(idx, 0, n - 1)], 1.0))
    x = synth.pulses_to_wave(times, sizes, SR, n, synth.door(SR, int(rng.integers(1, 10 ** 6))))
    x = x / (np.sqrt(np.mean(x ** 2)) + 1e-12) * 0.05; x = x + rng.standard_normal(n) * 0.05 * 10 ** (-rng.uniform(12, 35) / 20)
    if rng.uniform() < 0.5: x = synth.level(x, SR, rng.uniform(0.1, 0.5))
    return x / max(1.0, np.abs(x).max() / 0.98)

if __name__ == '__main__':
    world, outdir = sys.argv[1], sys.argv[2]; N = int(sys.argv[3]) if len(sys.argv) > 3 else 26
    os.makedirs(outdir, exist_ok=True); rng = np.random.default_rng(dict(A=11, B=22, C=33, D=44)[world]); S = []
    for k in range(N):
        p = os.path.join(outdir, 'm%s%02d.wav' % (world, k + 1)); wavio.write(p, SR, clip(world, rng)); S.append(dict(source='%s%02d' % (world, k + 1), wavs=[p]))
    json.dump(S, open(os.path.join(outdir, 'set.json'), 'w'), indent=1); print('world %s: %d made-up sources in %s' % (world, N, outdir))
