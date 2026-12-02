"""ink-look.py SET -- after the referee's third look: does the print on a page explain the fall?  For the counted leaves of the copies that count
(SET 2: the mended count of the second set; SET 1: the first set's mended count), with each copy's left and right pages on levels of their own:
 A  how the ink goes along the table: the slope of a page's ink on x = 100000 / N, copy by copy (above nought: more print at the head);
 B  how much the paper measure gives way to ink: L on ink, within copies and sides, x in the model (pooled over all copies);
 C  the fall with the ink taken out: the slope of L on x with the ink in the fit, copy by copy, beside the slope without it.
Looked at after the fact; nothing here was sealed."""
import csv, sys
import numpy as np
sys.path.insert(0, '/home/agent2/wear')
W = '/home/agent2/wear/'; which = sys.argv[1]
if which == '2':
    import mend_e as M
    C = M.copies(W + 'tones-2.csv', W + 'tables-23.csv', '/home/agent2/wear-data/items23', W + 'set-23.txt', cands=W + 'candidates-23.csv', anchors=W + 'anchors-2e.csv'); ok = set(open(W + 'confirmed-2e.txt').read().split()); inkf = W + 'ink-2.csv'
else:
    import mend as M
    C = M.copies(W + 'tones-1.csv', W + 'tables.csv', '/home/agent2/wear-data/items', W + 'set-test.txt', cands=W + 'candidates.csv', anchors=W + 'anchors-1.csv'); ok = set(open(W + 'confirmed-1.txt').read().split()); inkf = W + 'ink-1.csv'
C = [c for c in C if c['identifier'] in ok and c['kind'] == 'log']
COL = sys.argv[2] if len(sys.argv) > 2 else 'ink'                          # 'ink' (the paper less the block's mean) or 'dark' (the share of pixels far darker than the paper, in hundredths)
INK = {(r['identifier'], int(r['leaf'])): float(r[COL]) * (100 if COL == 'dark' else 1) for r in csv.DictReader(open(inkf))}
print('the ink measure: ' + COL)
def fit(c, with_ink):
    lv = c['leaves']; x = 100000 / np.array(c['m']); L = np.array(c['L']); par = np.array([l % 2 for l in lv]); ink = np.array([INK[(c['identifier'], l)] for l in lv])
    sides = sorted(set(par.tolist())); cols = [(par == s).astype(float) for s in sides] + [x] + ([ink] if with_ink else [])
    X = np.stack(cols, 1); b = np.linalg.lstsq(X, L, rcond=None)[0]; k = len(sides)
    bi = np.linalg.lstsq(np.stack([(par == s).astype(float) for s in sides] + [x], 1), ink, rcond=None)[0][k]
    return b[k], (b[k + 1] if with_ink else float('nan')), bi, float(np.mean(ink))
for name, V in (('short', [c for c in C if not c['long']]), ('long', [c for c in C if c['long']])):
    if not V: continue
    R0 = [fit(c, False) for c in V]; R1 = [fit(c, True) for c in V]
    s0 = np.array([r[0] for r in R0]); s1 = np.array([r[0] for r in R1]); bi = np.array([r[2] for r in R0]); co = np.array([r[1] for r in R1]); mi = np.array([r[3] for r in R0])
    print('SET %s, %s tables: %d copies; mean ink of a table page: median %.1f' % (which, name, len(V), float(np.median(mi))))
    print('  A  ink on x: above nought (more print at the head) in %d of %d; median %.2f units of ink from the end (x = 0.1) to the head (x = 1): %.2f' % ((bi > 0).sum(), len(V), float(np.median(bi)), 0.9 * float(np.median(bi))))
    print('  B  L on ink within copies (x in the fit): median %.3f units of L for a unit of ink; below nought in %d of %d' % (float(np.median(co)), (co < 0).sum(), len(V)))
    print('  C  slopes of L on x below nought: %d of %d without the ink in the fit; %d of %d with it; median slope %.2f without, %.2f with; signs that change: %d' % ((s0 < 0).sum(), len(V), (s1 < 0).sum(), len(V), float(np.median(s0)), float(np.median(s1)), int(((s0 < 0) != (s1 < 0)).sum())))
    # pooled: one coefficient of L on ink for all copies (each copy and side with a level and a slope on x of its own)
    num = den = 0.0
    for c in V:
        lv = c['leaves']; x = 100000 / np.array(c['m']); L = np.array(c['L']); par = np.array([l % 2 for l in lv]); ink = np.array([INK[(c['identifier'], l)] for l in lv]); sides = sorted(set(par.tolist()))
        X = np.stack([(par == s).astype(float) for s in sides] + [x], 1); rL = L - X @ np.linalg.lstsq(X, L, rcond=None)[0]; rI = ink - X @ np.linalg.lstsq(X, ink, rcond=None)[0]; num += float(rL @ rI); den += float(rI @ rI)
    g = num / den; s2 = np.array([fit(c, False)[0] - g * fit(c, False)[2] for c in V])
    print('  B2 pooled: %.3f units of L for a unit of ink.  C2 with that one allowance: slopes below nought %d of %d; median slope %.2f; what the print alone would make of the median copy: %.2f of slope' % (g, (s2 < 0).sum(), len(V), float(np.median(s2)), g * float(np.median(bi))))
