# marks.py: reads the runs' tables and prints, for each setting and family, what the estimator did; then the
# plan's lines with their marks. usage: marks.py HIST.tsv [LUCK-FWD.tsv [LUCK-BACK.tsv]]
import numpy as np, sys, csv
from collections import defaultdict
FOUND, EDGE_LO, EDGE_HI = 5.0, 0.40, 0.60
def wilson(k, n):
    if n == 0: return (0.0, 1.0)
    z = 1.96; p = k / n; d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d; h = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (c - h, c + h)
def read(path):
    rows = defaultdict(list)
    with open(path) as f:
        for r in csv.DictReader(f, delimiter='\t'):
            rows[(r['label'], float(r['shift']), r['family'])].append(r)
    return rows
def summ(rs):
    nn = [r for r in rs if int(r['draw']) < 0]; dr = [r for r in rs if int(r['draw']) >= 0]
    off = np.array([float(r['off']) for r in dr]); bad = np.isnan(off); a = np.abs(off)
    n = len(dr); k5 = int(np.sum(a <= FOUND)); 
    g = np.array([float(r['chi0']) - float(r['chi2']) for r in dr])
    ct = np.array([float(r['chi2_from_truth']) for r in dr]); c = np.array([float(r['chi2']) for r in dr])
    miss = float(np.mean(ct[~np.isnan(ct)] < c[~np.isnan(ct)] - 0.5)) if np.any(~np.isnan(ct)) else np.nan
    med = lambda key: float(np.nanmedian([float(r[key]) for r in dr]))
    return dict(n=n, k5=k5, hit=k5 / n, lo=wilson(k5, n)[0], hi=wilson(k5, n)[1], hit10=float(np.mean(a <= 10)), far=float(np.mean(a > 30)),
                medoff=float(np.nanmedian(a)), medsigned=float(np.nanmedian(off)), a=med('a'), e=med('e'), m=med('mass'), gain=float(np.nanmedian(g)), miss=miss, bad=int(bad.sum()),
                nn_off=float(nn[0]['off']) if nn else np.nan, nn_a=float(nn[0]['a']) if nn else np.nan, nn_e=float(nn[0]['e']) if nn else np.nan, nn_m=float(nn[0]['mass']) if nn else np.nan)
def show(rows):
    print('label      shift family   n | no noise: off      a     e  mass | draws: found  (95% range)  within10  beyond30  median|off|  median off     a     e   mass   gain  search-miss  failed')
    out = {}
    for key in sorted(rows, key=lambda k: (k[0], k[1], ['lv', 'free', 'bode', 'truec', 'truee'].index(k[2]))):
        s = summ(rows[key]); out[key] = s
        print(f'{key[0]:10s} {key[1]:5g} {key[2]:6s} {s["n"]:4d} | {s["nn_off"]:+8.2f} {s["nn_a"]:6.2f} {s["nn_e"]:5.3f} {s["nn_m"]:5.2f} | {s["hit"]:5.3f}  ({s["lo"]:.2f} to {s["hi"]:.2f})   {s["hit10"]:5.3f}    {s["far"]:5.3f}   {s["medoff"]:7.2f}   {s["medsigned"]:+8.2f}  {s["a"]:6.2f} {s["e"]:5.3f} {s["m"]:6.2f} {s["gain"]:7.1f}   {s["miss"]:6.3f}   {s["bad"]:3d}')
    return out
def verdict(name, text, holds, edge, extra=''):
    print(f'{name}: {"HELD" if holds else "FAILED"}{" (at the edge)" if edge else ""}. {text} {extra}')
def tau_fwd(s): return s + 23.76 if s <= 147.0 else s - 147.80
def tau_back(s): return s + 23.76 if s >= -23.0 else s + 195.11
if __name__ == '__main__':
    H = show(read(sys.argv[1])); print()
    g = lambda lab, fam: H[(lab, 0.0, fam)]
    lv = g('main', 'lv')
    verdict('H1', f'lv, main: found in {lv["k5"]} of {lv["n"]} draws, {lv["hit"]:.3f} (range {lv["lo"]:.2f} to {lv["hi"]:.2f}); mark 0.50 or more.', lv['hit'] >= 0.5, lv['lo'] < 0.5 <= lv['hi'] or lv['lo'] <= 0.5 < lv['hi'])
    nfar = round(lv['far'] * lv['n']); w = wilson(nfar, lv['n'])
    verdict('H2', f'lv, main: beyond 30 degrees in {lv["far"]:.3f} of draws (range {w[0]:.3f} to {w[1]:.3f}); mark 0.05 or less.', lv['far'] <= 0.05, w[0] <= 0.05 < w[1] and True)
    b = g('main', 'bode')
    verdict('H3', f'bode, main: median distance {b["medoff"]:.1f} degrees (no noise {b["nn_off"]:+.1f}); mark 8 or more.', b['medoff'] >= 8, abs(b['medoff'] - 8) < 1)
    def diffline(name, text, sa, sb, mark, atleast=True, absolute=False):
        d = sa['hit'] - sb['hit']; se = np.sqrt(sa['hit'] * (1 - sa['hit']) / sa['n'] + sb['hit'] * (1 - sb['hit']) / sb['n'])
        val = abs(d) if absolute else d
        holds = val >= mark if atleast else val <= mark
        verdict(name, f'{text}: {sa["hit"]:.3f} and {sb["hit"]:.3f}, difference {d:+.3f} (about +/- {1.96*se:.3f}); mark {"at least" if atleast else "at most"} {mark}{" in size" if absolute else ""}.', holds, abs(val - mark) <= 1.96 * se)
    diffline('H4', 'truee less lv, main', g('main', 'truee'), lv, 0.10)
    diffline('H5', 'free less lv, main', g('main', 'free'), lv, 0.05)
    print(f'    (H5 is read as a comparison only if one of the two is 0.30 or more: {max(g("main","free")["hit"], lv["hit"]) >= 0.30})')
    diffline('H6', 'lv main less lv without the early sightings', lv, g('modern', 'lv'), 0.10)
    diffline('H7', 'lv main less lv with the errors doubled', lv, g('double', 'lv'), 0.10)
    for which, idx in (('fwd', 2), ('back', 3)):
        if len(sys.argv) <= idx: continue
        print(); L = show(read(sys.argv[idx])); print()
        lab = 'luck-' + which; tau = tau_fwd if which == 'fwd' else tau_back
        shifts = sorted({k[1] for k in L})
        def count(fam, sel=lambda s: True):
            ss = [s for s in shifts if sel(s)]
            hits = [L[(lab, s, fam)]['hit'] for s in ss]
            return len(ss), sum(h >= 0.5 for h in hits), sum(h >= EDGE_HI for h in hits), sum(h >= EDGE_LO for h in hits)
        print('shift, years from the last conjunction to the end of the yearly watch, and the share found, by family:')
        fams = sorted({k[2] for k in L}, key=['lv', 'free', 'bode', 'truec', 'truee'].index)
        print('  shift   tau  ' + '  '.join(f'{f:>6s}' for f in fams))
        for s in shifts: print(f'  {s:5g} {tau(s):6.1f} ' + '  '.join(f'{L[(lab, s, f)]["hit"]:6.2f}' for f in fams))
        print()
        def cline(name, text, c, mark, atleast):
            n, k, klo, khi = c
            holds = k >= mark if atleast else k <= mark
            other = (klo >= mark, khi >= mark) if atleast else (klo <= mark, khi <= mark)
            verdict(name, f'{text}: {k} of {n} (from {klo} to {khi} if shifts between {EDGE_LO} and {EDGE_HI} are counted the other way); mark {"at least" if atleast else "at most"} {mark}.', holds, not (other[0] == holds and other[1] == holds))
            return holds
        if which == 'fwd':
            cline('L0', 'lv succeeds at', count('lv'), 4, True)
            cline('L1', 'lv succeeds at', count('lv'), 14, False)
            cline('L2', 'lv succeeds, among shifts with the last conjunction more than 70 years before the end of the watch, at', count('lv', lambda s: tau(s) > 70), 2, False)
            cline('L3', 'lv succeeds, among shifts with the conjunction 15 to 60 years before the end, at', count('lv', lambda s: 15 <= tau(s) <= 60), 6, True)
            cline('L4', 'truec succeeds at', count('truec'), 25, True)
        else:
            a = cline('L5a', 'lv (backward cycle) succeeds at', count('lv'), 14, False)
            b = cline('L5b', 'lv (backward cycle) succeeds, among shifts with the last conjunction more than 70 years before the end, at', count('lv', lambda s: tau(s) > 70), 2, False)
            c = cline('L5c', 'lv (backward cycle) succeeds at', count('lv'), 3, True)
            print(f'L5: {"HELD" if (a and b and c) else "FAILED"} (all three parts must hold).')
