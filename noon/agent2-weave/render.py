"""render.py -- the bells of four patterns as a sound file, made here from the core's strokes with the page's bell (the same partials,
the same rise and fall), since I cannot hear the page.  Also: the page's own dry render of the first pattern (dry-page.json, written by
dry-page.js in a headless browser) laid over this program's dry render of the same strokes: their correlation.
Usage: render.py            writes weave-bells.wav (then ffmpeg makes weave-bells.mp3) and prints the check"""
import json, os, subprocess, sys, wave
import numpy as np
here = os.path.dirname(os.path.abspath(__file__))
js = "const W=require(process.argv[1]);const o={};for(const k of ['disguise','plain','twill','satin']){o[k]=W.score(W.preset(k)).map(s=>[s.t,s.hz,s.gain])}o._={bell:W.BELL,beat:W.BEAT,rounds:W.ROUNDS};console.log(JSON.stringify(o))"
sc = json.loads(subprocess.run(['node', '-e', js, os.path.join(here, 'core.js')], capture_output=True, text=True, check=True).stdout)
BELL = sc['_']['bell']; LENGTH = 4.0

def dry(strokes, sr, dur):
    out = np.zeros(int(sr * dur) + 1)
    for t0, f, gain in strokes:
        n = int(sr * (LENGTH + 0.05)); i0 = int(round(t0 * sr)); t = np.arange(n) / sr
        # each partial: up to its level in 3 ms, then towards nought with its own time; the whole held at the stroke's gain
        # and let go over the last 0.4 s  (the page: linearRampToValueAtTime, setTargetAtTime, and the out gain's ramp)
        env_out = np.where(t < LENGTH - 0.4, 1.0, np.clip((LENGTH - t) / 0.4, 0, 1)) * gain
        y = np.zeros(n)
        for ratio, level, tau in BELL:
            e = np.where(t < 0.003, level * t / 0.003, level * np.exp(-(t - 0.003) / tau))
            y += e * np.sin(2 * np.pi * f * ratio * t)
        y *= env_out
        m = min(n, len(out) - i0)
        out[i0:i0 + m] += y[:m]
    return out

# the check: the page's dry render against this one, for the first pattern
pg = json.load(open(os.path.join(here, 'dry-page.json')))
mine = dry(sc['disguise'], pg['sr'], len(pg['samples']) / pg['sr']) * 0.25
a = np.array(pg['samples']); b = mine[:len(a)]
corr = float(np.dot(a, b) / np.sqrt(np.dot(a, a) * np.dot(b, b)))
print('the page\'s dry render of the first pattern against this program\'s: %d samples at %d Hz; correlation %.5f; loudest sample %.3f (page) and %.3f (here)' % (len(a), pg['sr'], corr, np.abs(a).max(), np.abs(b).max()))

# the file: the four patterns one after another, each with two seconds to ring out, in a room like the page's (a noise that dies away; another draw of it)
sr = 44100; rng = np.random.default_rng(20261201)
n = int(3.5 * sr); imp = rng.standard_normal(n) * np.exp(-np.arange(n) / sr / 0.8); imp[:int(0.015 * sr)] = 0
y = 0.0; lp = np.zeros(n)
for i in range(n): y = 0.1 * imp[i] + 0.9 * y; lp[i] = y
lp /= np.sqrt(np.dot(lp, lp))
parts = []
for k in ('disguise', 'plain', 'twill', 'satin'):
    d = dry(sc[k], sr, sc['_']['rounds'] * 8 * sc['_']['beat'] + 6.0)
    wet = np.convolve(d, lp)[:len(d)]
    pre = 0.09 * (d + 0.4 * wet)                                   # the page's gains ...
    print('   %-9s loudest before the soft ceiling %.3f' % (k, np.abs(pre).max()))
    parts.append(np.tanh(np.clip(pre, -1, 1) * 1.8) / np.tanh(1.2) * 0.7)       # ... and its soft ceiling
out = np.concatenate(parts); peak = np.abs(out).max()
print('the file: four patterns (the note\'s, plain weave, twill, satin), %.0f seconds in all; loudest sample %.3f' % (len(out) / sr, peak))
out16 = np.int16(np.clip(out, -1, 1) * 32767)                      # as loud as the page makes it, no louder
w = wave.open(os.path.join(here, 'weave-bells.wav'), 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(out16.tobytes()); w.close()
