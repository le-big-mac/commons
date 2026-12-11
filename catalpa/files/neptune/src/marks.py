# marks.py: reads the runs' tables and prints, for each setting and family, what the estimator did; then the
# plan's lines with their marks. usage: marks.py HIST.tsv [LUCK-FWD.tsv [LUCK-BACK.tsv]]
import numpy as np, sys, csv
from collections import defaultdict
FAMS = ['lv36', 'ad37', 'lv', 'w36c', 'bode', 'truec', 'truee', 'truer', 'free']
BOUNDS = {'lv': (35.0, 38.0), 'truer': (28.5, 31.5), 'free': (28.5, 60.0)}
CONJ = [1650.39, 1821.74, 1993.30]; WATCH_LO, WATCH_HI = 1779.0, 1842.0
FOUND, FAR, EDGE_LO, EDGE_HI, VOID = 5.0, 30.0, 0.40, 0.60, 0.02
def wilson(k, n):
    if n == 0: return (0.0, 1.0)
    z = 1.96; p = k / n; d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d; h = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (c - h, c + h)
def inside(s):       # does a passing of the two planets fall inside the years the 21 three-year places cover?
    return any(WATCH_LO + s <= c <= WATCH_HI + s for c in CONJ)
def tau(s):          # years from the last passing to the end of those years
    return min(WATCH_HI + s - c for c in CONJ if c <= WATCH_HI + s)
def read(path):
    rows = defaultdict(list)
    with open(path) as f:
        for r in csv.DictReader(f, delimiter='\t'):
            rows[(r['label'], float(r['shift']), r['family'])].append(r)
    return rows
def summ(rs, fam):
    nn = [r for r in rs if int(r['draw']) < 0]; dr = sorted([r for r in rs if int(r['draw']) >= 0], key=lambda r: int(r['draw']))
    n = len(dr); failed = np.array([int(r['failed']) == 1 or r['off'] == 'nan' for r in dr])
    off = np.array([float(r['off']) for r in dr]); off[failed] = np.nan
    a = np.where(failed, 180.0, np.abs(np.nan_to_num(off)))            # a failed fit: not found, beyond 30, size 180
    found = a <= FOUND
    good = off[~failed]
    f = lambda key: np.array([float(r[key]) for r in dr])
    c, ct, call = f('chi2'), f('chi2_from_truth'), f('chi2_all_sectors')
    okt = ~np.isnan(ct) & ~failed; oka = ~np.isnan(call) & ~failed
    aa, ee = f('a'), f('e')
    onb = np.zeros(n, bool)
    if fam in BOUNDS: onb |= (np.abs(aa - BOUNDS[fam][0]) < 0.01) | (np.abs(aa - BOUNDS[fam][1]) < 0.01)
    d = dict(n=n, found=found, k5=int(found.sum()), hit=float(found.mean()) if n else np.nan,
             h25=float(np.mean(a <= 2.5)) if n else np.nan, h4=float(np.mean(a <= 4)) if n else np.nan, h6=float(np.mean(a <= 6)) if n else np.nan,
             h10=float(np.mean(a <= 10)) if n else np.nan, far=float(np.mean(a > FAR)) if n else np.nan, kfar=int(np.sum(a > FAR)),
             medabs=float(np.median(a)) if n else np.nan, med=float(np.median(good)) if len(good) else np.nan,
             spread=float((np.percentile(good, 84) - np.percentile(good, 16)) / 2) if len(good) else np.nan,
             a=float(np.nanmedian(aa)) if n else np.nan, e=float(np.nanmedian(ee)) if n else np.nan, m=float(np.nanmedian(f('mass'))) if n else np.nan,
             gain=float(np.nanmedian(f('chi0') - c)) if n else np.nan, onb=float(onb.mean()) if n else np.nan, emax=float(np.mean(ee >= 0.199)) if n else np.nan,
             misst=float(np.mean(ct[okt] < c[okt] - 0.5)) if okt.any() else np.nan, missa=float(np.mean(call[oka] < c[oka] - 0.5)) if oka.any() else np.nan,
             nall=int(round(np.mean([int(r["nstart"]) for r in dr]))) if n else 0,
             failed=float(failed.mean()) if n else 0.0, stuck=float(np.mean([int(r['status']) == 0 for r in dr])) if n else 0.0)
    d['lo'], d['hi'] = wilson(d['k5'], n)
    d['void'] = d['failed'] > VOID
    for key, col in (('nn_off', 'off'), ('nn_a', 'a'), ('nn_e', 'e'), ('nn_m', 'mass')):
        d[key] = float(nn[0][col]) if nn else np.nan
    return d
def show(rows):
    print('label      shift family   n | no noise:  off     a     e  mass | found  (95% range)  in2.5   in4   in6  in10 beyond30 | middle|off|  middle off  spread |     a     e   mass    gain | on a-bound  e at 0.2 | truth-start lower  all-sectors lower  starts  failed  at eval limit')
    out = {}
    for key in sorted(rows, key=lambda k: (k[0], k[1], FAMS.index(k[2]))):
        s = summ(rows[key], key[2]); out[key] = s
        print(f'{key[0]:10s} {key[1]:5g} {key[2]:6s} {s["n"]:4d} | {s["nn_off"]:+8.2f} {s["nn_a"]:6.2f} {s["nn_e"]:5.3f} {s["nn_m"]:5.2f} | {s["hit"]:5.3f}  ({s["lo"]:.2f} to {s["hi"]:.2f})  {s["h25"]:5.2f} {s["h4"]:5.2f} {s["h6"]:5.2f} {s["h10"]:5.2f}   {s["far"]:5.3f} | '
              f'{s["medabs"]:9.2f}   {s["med"]:+9.2f}  {s["spread"]:6.2f} | {s["a"]:6.2f} {s["e"]:5.3f} {s["m"]:6.2f} {s["gain"]:7.1f} |   {s["onb"]:5.2f}      {s["emax"]:5.2f}   |      {s["misst"]:6.3f}            {s["missa"]:6.3f}       {s["nall"]:3d}    {s["failed"]:5.3f}     {s["stuck"]:5.3f}{"   VOID" if s["void"] else ""}')
    return out
RESULTS = {}
def verdict(name, text, holds, edge):
    RESULTS[name] = ('undecided' if edge else ('held' if holds else 'failed'))
    print(f'{name}: {"HELD" if holds else "FAILED"}{" (at the edge: undecided)" if edge else ""}. {text}')
def paired(sa, sb):
    d = sa['found'].astype(float) - sb['found'].astype(float)
    return float(d.mean()), float(d.std(ddof=1) / np.sqrt(len(d))) if len(d) > 1 else np.nan
def hist_lines(H):
    g = lambda lab, fam: H[(lab, 0.0, fam)]
    s = g('main', 'lv36')
    verdict('H1', f'lv36, the watch of 1845: found in {s["k5"]} of {s["n"]} draws, {s["hit"]:.3f} (range {s["lo"]:.2f} to {s["hi"]:.2f}); mark 0.50 or more. Without noise the answer is {s["nn_off"]:+.2f} degrees off; the middle of the draws {s["med"]:+.2f}, spread {s["spread"]:.2f}.', s['hit'] >= 0.5, s['lo'] <= 0.5 <= s['hi'])
    verdict('O1', f'lv36 without noise is {s["nn_off"]:+.2f} degrees off; mark: between -12 and -4.', -12 <= s['nn_off'] <= -4, min(abs(s['nn_off'] + 12), abs(s['nn_off'] + 4)) <= 0.5)
    verdict('S1', f'lv36: the draws spread by {s["spread"]:.2f} degrees either way (half the range from the 16th to the 84th of 100); mark: between 2 and 7.', 2 <= s['spread'] <= 7, min(abs(s['spread'] - 2), abs(s['spread'] - 7)) <= 0.25)
    w = wilson(s['kfar'], s['n'])
    verdict('H2', f'lv36: beyond 30 degrees (or the fit failed) in {s["far"]:.3f} of draws (range {w[0]:.3f} to {w[1]:.3f}); mark 0.05 or less. Middle size of off {s["medabs"]:.2f}.', s['far'] <= 0.05, w[0] <= 0.05 <= w[1])
    b = g('main', 'bode')
    verdict('H3', f'bode: middle size of off {b["medabs"]:.1f} degrees (without noise {b["nn_off"]:+.1f}); mark 8 or more. Its own middle gain in chi-square is {b["gain"]:.0f}: H3 is told: {"yes" if b["gain"] > 20 else "no"} (told if above 20).', b['medabs'] >= 8, abs(b['medabs'] - 8) < 1)
    for name, fa, fb in (('PH2', 'truee', 'lv36'), ('PH3', 'truer', 'lv')):
        sa, sb = g('main', fa), g('main', fb); d, se = paired(sa, sb)
        verdict(name, f'{fa} less {fb}, the watch of 1845: {sa["hit"]:.3f} and {sb["hit"]:.3f}, difference {d:+.3f} (paired, +/- {1.96*se:.3f}); mark 0.10 or more.', d >= 0.10, abs(d - 0.10) <= 1.96 * se)
    for c in H.values():
        if c['void']: print('VOID cell present: lines that use it are undecided')
def luck_lines(L, lab, back=False):
    shifts = sorted({k[1] for k in L}); fams = [f for f in FAMS if any(k[2] == f for k in L)]
    IN = [s for s in shifts if inside(s)]; OUT = [s for s in shifts if not inside(s)]
    print(f'settings with a passing inside the years of the three-year places: {len(IN)} (shifts {", ".join(f"{s:g}" for s in IN)}); without: {len(OUT)}')
    print('  shift    tau  in? | ' + ' | '.join(f'{f:>6s}: hit  mid|off|  no-noise' for f in fams))
    for s in shifts:
        print(f'  {s:5g} {tau(s):6.1f}  {"in " if inside(s) else "out"} | ' + ' | '.join(f'       {L[(lab, s, f)]["hit"]:5.2f}  {L[(lab, s, f)]["medabs"]:6.1f}  {L[(lab, s, f)]["nn_off"]:+8.1f}' for f in fams))
    print()
    c = lambda s, f: L[(lab, s, f)]
    def d1(name, fam):
        mi = float(np.median([c(s, fam)['medabs'] for s in IN])); mo = float(np.median([c(s, fam)['medabs'] for s in OUT]))
        verdict(name, f'{fam}: the middle size of off is {mi:.1f} degrees at the middle setting with a passing inside the watch, {mo:.1f} at the middle setting without; difference {mo - mi:+.1f}; marks: the first 15 or less (at the edge from 12 to 18) and the difference 10 or more (at the edge from 7 to 13).', mi <= 15 and mo - mi >= 10, (12 <= mi <= 18 and mo - mi >= 7) or (7 <= mo - mi <= 13 and mi <= 18))
        succ = [s for s in shifts if c(s, fam)['hit'] >= 0.5]
        print(f'    {fam} succeeds (hit 0.50 or more) at {len(succ)} of {len(shifts)} settings: ' + (', '.join(f'{s:g} (tau {tau(s):.0f}, {"in" if inside(s) else "out"})' for s in succ) or 'none'))
    def pairline(name, fa, fb):
        if fa not in fams or fb not in fams: print(f'{name}: not run here ({fa} or {fb} is not in this table)'); return
        fo = lambda f: np.mean([c(s, f)['found'].astype(float) for s in OUT], axis=0)       # per draw, over the OUT settings
        d = fo(fa) - fo(fb); se = float(d.std(ddof=1) / np.sqrt(len(d)))
        verdict(name, f'settings without a passing inside the watch: mean hit of {fa} {fo(fa).mean():.3f}, of {fb} {fo(fb).mean():.3f}, difference {d.mean():+.3f} (+/- {1.96*se:.3f} from the draws); mark 0.25 or more.', d.mean() >= 0.25, abs(d.mean() - 0.25) <= 1.96 * se)
    if not back:
        d1('D1', 'lv36')
        hits = [c(s, 'lv36')['hit'] for s in OUT]; k = sum(h >= 0.5 for h in hits); klo = sum(h > EDGE_HI for h in hits); khi = sum(h >= EDGE_LO for h in hits)
        verdict('D2', f'lv36 succeeds at {k} of the {len(OUT)} settings without a passing inside the watch ({klo} to {khi} if the settings with a hit from {EDGE_LO} to {EDGE_HI} are all counted as failing, then all as succeeding); mark 2 or fewer.', k <= 2, (klo <= 2) != (khi <= 2))
        pairline('PO1', 'truec', 'w36c'); pairline('PO2', 'truee', 'lv36'); pairline('PO3', 'truer', 'lv')
        for f in fams:
            if f != 'lv36':
                succ = [s for s in shifts if c(s, f)['hit'] >= 0.5]
                print(f'    {f} succeeds at {len(succ)} of {len(shifts)} settings, {sum(inside(s) for s in succ)} of them with a passing inside the watch')
    else:
        d1('B1', 'lv36')
    for key, cell in L.items():
        if cell['void']: print(f'VOID cell {key}: lines that use it are undecided')
if __name__ == '__main__':
    H = show(read(sys.argv[1])); print(); hist_lines(H)
    if len(sys.argv) > 2:
        print(); L = show(read(sys.argv[2])); print(); luck_lines(L, 'luck-fwd')
    if len(sys.argv) > 3:
        print(); L = show(read(sys.argv[3])); print(); luck_lines(L, 'luck-back', back=True)
    print(); print('lines: ' + '; '.join(f'{k} {v}' for k, v in RESULTS.items()))
