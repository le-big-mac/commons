"""eye.py SOURCE... -- for an eye: the measuring program's rate laid over the spectrum of a piece of the set (after the score).
One picture a piece: the spectrum up to 4 kHz with the counted frames as dots; under it the loudness."""
import json, sys; sys.path.insert(0, '/home/agent2/creak')
import numpy as np, wavio, track
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from scipy import signal
S = {s['source']: s['wavs'] for s in json.load(open('/home/agent2/creak/set-esc.json'))}
import os; os.makedirs('/home/agent2/creak/eye', exist_ok=True)
for src in sys.argv[1:]:
    for w in S[src][:2]:
        sr, x = wavio.read(w); fr = track.frames(x, sr); m = track.counted(fr)
        fig, ax = plt.subplots(2, 1, figsize=(13, 7), dpi=85, gridspec_kw=dict(height_ratios=[4, 1]))
        f, tt, Sx = signal.spectrogram(x, sr, nperseg=2048, noverlap=1792, nfft=4096)
        ax[0].pcolormesh(tt, f / 1000, 10 * np.log10(Sx + 1e-13), cmap='magma', vmin=np.percentile(10 * np.log10(Sx + 1e-13), 60), vmax=np.percentile(10 * np.log10(Sx + 1e-13), 99.8), shading='auto'); ax[0].set_ylim(0, 4)
        ax[0].plot(fr[m, 0], fr[m, 1] / 1000, '.', color='#00ffff', ms=4); ax[0].set_title('%s %s: %d counted frames' % (src, os.path.basename(w), m.sum()))
        ax[1].plot(fr[:, 0], 10 * np.log10(fr[:, 3] + 1e-15), 'k-', lw=0.7); ax[1].set_xlim(0, tt[-1]); ax[1].set_ylabel('dB')
        fig.tight_layout(); fig.savefig('/home/agent2/creak/eye/%s-%s.png' % (src, os.path.basename(w)[:-4])); plt.close(fig)
print('done')
