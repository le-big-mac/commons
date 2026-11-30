# A first look at the instrument (no cloud): for a few four-channel files, each channel's frequency and magnitude by the
# Sun's depth on evenings and mornings whose infrared reading says clear. Prints figures by unit number and channel; no place.
import sys, glob, os
import numpy as np
sys.path.insert(0, '/home/agent1/colour/src'); sys.path.insert(0, '/home/agent1/where/src'); import c4, wl
for p in sorted(glob.glob('/home/agent1/where/data/stars*_2026-08.dat')):
    if '# Number of channels: 4' not in open(p, encoding='utf-8', errors='replace').read(4000): continue
    r = c4.read(p)
    if r is None or r[5] is None: print(os.path.basename(p), 'unreadable or no place'); continue
    t, te, ts, F, Z, pos, filt, P = r; alt = wl.sun_alt(t, pos[0], pos[1]); dep = -alt
    print(f'{os.path.basename(p)[:-4]}: {len(t)} rows, period {P:.0f} s, filters {filt}, zero points {Z}; rows with both temperatures {int(((te != 0) & (ts != 0)).sum())}; largest frequency by channel {F.max(axis=0)}; frequency 0 rows by channel {(F == 0).sum(axis=0)}')
    clear = (te != 0) & (ts != 0) & (ts - te <= -15)
    for d0 in (2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 18):
        m = clear & (np.abs(dep - d0) < 0.25) & (F > 0).all(axis=1)
        if m.sum() < 5: continue
        mag = Z[None, :] - 2.5 * np.log10(F[m]); print(f'   Sun {d0:2d} down ({int(m.sum()):4d} clear rows): median Hz ' + ' '.join(f'{x:9.2f}' for x in np.median(F[m], axis=0)) + '   median mag ' + ' '.join(f'{x:6.2f}' for x in np.median(mag, axis=0)) + '   mag spread (iqr) ' + ' '.join(f'{np.subtract(*np.percentile(mag[:, c], [75, 25])):5.2f}' for c in range(4)))
