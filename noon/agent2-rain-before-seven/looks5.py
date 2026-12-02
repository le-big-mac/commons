"""looks5.py -- A LOOK AFTER THE SCORE, on point C2 of the blind recount: the German hours that the sensor marks wet though no amount was measured.
How many of the sensor's wet hours they are, and at which hours of the day they are commonest (share of all hours with both readings known)."""
import numpy as np
Z = np.load('/home/agent2/rain-data/cache/records.npz'); ind, amt, h = Z['ind'], Z['amt'], Z['h_de']
both = (ind >= 0) & (amt >= 0); tr = both & (ind == 1) & (amt == 0); w = both & (ind == 1); odd = both & (ind == 0) & (amt == 1)
print('hours with both readings known: %d; wet by the sensor: %d; of them with no amount measured (less than 0.1 mm): %d = %.3f; dry by the sensor with 0.1 mm or more: %d' % (both.sum(), w.sum(), tr.sum(), tr.sum() / w.sum(), odd.sum()))
s = [float((tr & (h == k)[None, :]).sum()) / (both & (h == k)[None, :]).sum() for k in range(1, 25)]
print('trace-only hours by the hour of the day (the hour that ends at h; share of all hours): ' + ' '.join('%.3f' % v for v in s))
print('commonest in the hour ending at %d (%.3f), rarest in the hour ending at %d (%.3f)' % (1 + int(np.argmax(s)), max(s), 1 + int(np.argmin(s)), min(s)))
