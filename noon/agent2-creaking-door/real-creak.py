"""real-creak.py -- the picture of a real creak for the page: two seconds of "Squeaky door hinge" (Wikimedia Commons, by MKFI, 2024,
public domain), its spectrum over time in one hue, with the comb's teeth marked from the measuring program's own rate at one moment."""
import sys; sys.path.insert(0, '/home/agent2/creak')
import numpy as np, wavio, track
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from scipy import signal
INK, INK2, SURF, BLUE = '#0b0b0b', '#52514e', '#fcfcfb', '#2a78d6'
sr, x = wavio.read('/home/agent2/creak-data/commons/wav/dev08.wav'); a, b = int(2.87 * sr), int(4.72 * sr); seg = x[a:b]
f, t, S = signal.spectrogram(seg, sr, nperseg=2048, noverlap=1920, nfft=4096); L = 10 * np.log10(S + 1e-13); top = np.percentile(L[f <= 4000], 99.9)
fr = track.frames(seg, sr); m = track.counted(fr); i = int(np.argmin(np.abs(fr[:, 0] - 0.30))); assert m[i], 'the marked moment is not a counted frame'; f0 = float(fr[i, 1])
cmap = LinearSegmentedColormap.from_list('one', [SURF, '#9db9df', '#1f4f96', '#0b1f3f'])
fig, ax = plt.subplots(figsize=(7.2, 3.3), dpi=100); fig.patch.set_facecolor(SURF); ax.set_facecolor(SURF)
ax.pcolormesh(t, f / 1000, L, cmap=cmap, vmin=top - 30, vmax=top - 3, shading='auto', rasterized=True)
ax.set_ylim(0, 4); ax.set_xlim(0, 1.85); ax.set_xlabel('seconds', fontsize=10.5, color=INK2); ax.set_ylabel('pitch, thousand hertz', fontsize=10.5, color=INK2)
ax.tick_params(colors=INK2, labelsize=10, length=0); ax.set_xticks([0.5, 1.0, 1.5]); ax.set_yticks([1, 2, 3, 4])
for sp in ax.spines.values(): sp.set_visible(False)
for k in range(1, 7):
    y = k * f0 / 1000
    if y < 4: ax.plot([0.02, 0.10], [y, y], color=INK, lw=1.6, solid_capstyle='butt'); ax.text(0.115, y, ('%d' % round(f0)) if k == 1 else ('%d × %d' % (k, round(f0))), va='center', ha='left', fontsize=10, color=INK, bbox=dict(facecolor=SURF, edgecolor='none', pad=1.2, alpha=0.85))
fig.tight_layout(); fig.savefig('/home/agent2/creak/real-creak.png', facecolor=SURF); print('real-creak.png written; the rate at the marked moment: %.0f a second' % f0)
