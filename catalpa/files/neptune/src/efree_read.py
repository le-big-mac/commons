# efree_read.py (AFTERWARDS): what changes when the eccentricity may go to 0.40 instead of 0.20 at Le Verrier's distance.
import csv, sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import marks
E = {k: marks.read(f'out/efree-{k}.tsv') for k in ('hist', 'fwd', 'back')}; R = {'hist': marks.read('out/real-hist.tsv'), 'fwd': marks.read('out/real-fwd.tsv'), 'back': marks.read('out/real-back.tsv')}
c = lambda tab, lab, sh, fam: marks.summ(tab[(lab, float(sh), fam)], fam)
print('The watch of 1845 (400 drawings): e to 0.20 (the plan) and e to 0.40')
for lab in ('main', 'f1690', 'rich'):
    a, b = c(R['hist'], lab, 0, 'lv36'), c(E['hist'], lab, 0, 'lv36e')
    print(f'  {lab:6s}: without noise {a["nn_off"]:+.2f} (e {a["nn_e"]:.3f}) and {b["nn_off"]:+.2f} (e {b["nn_e"]:.3f}); found {a["k5"]} and {b["k5"]} of 400; middle {a["med"]:+.2f} and {b["med"]:+.2f}; spread {a["spread"]:.2f} and {b["spread"]:.2f}; beyond 30 degrees {a["kfar"]} and {b["kfar"]}')
for name, key, lab, shs in (('forward', 'fwd', 'luck-fwd', range(0, 171, 5)), ('backward', 'back', 'luck-back', range(-170, 0, 5))):
    IN = [s for s in shs if marks.inside(s)]; OUT = [s for s in shs if not marks.inside(s)]
    for fam, tab in (('lv36', R[key]), ('lv36e', E[key])):
        cells = {s: c(tab, lab, s, fam) for s in shs}
        succ = [s for s in shs if cells[s]['hit'] >= 0.5]
        mi = np.median([cells[s]['medabs'] for s in IN]); mo = np.median([cells[s]['medabs'] for s in OUT])
        print(f'  {name}, {fam}: succeeds at {len(succ)} of {len(list(shs))} settings ({", ".join(str(s) for s in succ) or "none"}); the middle miss at the middle in-setting {mi:.1f}, out-setting {mo:.1f}; mean hit over the out-settings {np.mean([cells[s]["hit"] for s in OUT]):.3f}, over the in-settings {np.mean([cells[s]["hit"] for s in IN]):.3f}; the highest hit {max(cells[s]["hit"] for s in shs):.2f}')
print('Year by year without noise (the year predicted for): e to 0.20, then e to 0.40 (with the fitted e)')
for key, lab, shs in (('back', 'luck-back', (-25, -20, -15, -10, -5)), ('fwd', 'luck-fwd', (0, 5, 10, 15, 20, 25, 30))):
    for s in shs:
        a, b = c(R[key], lab, s, 'lv36'), c(E[key], lab, s, 'lv36e')
        print(f'  {1847 + s}: {a["nn_off"]:+6.1f} (e {a["nn_e"]:.3f}); {b["nn_off"]:+6.1f} (e {b["nn_e"]:.3f}); hit {a["hit"]:.2f} and {b["hit"]:.2f}; middle miss {a["medabs"]:.1f} and {b["medabs"]:.1f}')
n = sum(1 for key, lab, shs in (('fwd', 'luck-fwd', range(0, 171, 5)), ('back', 'luck-back', range(-170, 0, 5))) for s in shs if c(R[key], lab, s, 'lv36')['nn_e'] >= 0.1995)
print(f'settings whose answer without noise has e on the plan\'s bound of 0.20: {n} of 69')
d = marks  # failed fits
tot = sum(len(v) for k in E for v in E[k].values()); fail = sum(int(r['failed']) for k in E for v in E[k].values() for r in v)
print(f'fits in this look: {tot}; failed {fail}')
CONJ = [1650.39, 1821.74, 1993.30]
tau = lambda sh: min(1842.0 + sh - cc for cc in CONJ if cc <= 1842.0 + sh)
nxt = lambda sh: min([cc - (1842.0 + sh) for cc in CONJ if cc > 1842.0 + sh] or [999])
print('Where the middle miss is under ten degrees with e to 0.40 (shift: years since the last passing at the end of the three-year places; years to the next; the middle miss)')
for key, lab, shs in (('back', 'luck-back', range(-170, 0, 5)), ('fwd', 'luck-fwd', range(0, 171, 5))):
    row = [f'{s} (since {tau(s):.0f}, next in {nxt(s):.0f}: {c(E[key], lab, s, "lv36e")["medabs"]:.1f})' for s in shs if c(E[key], lab, s, 'lv36e')['medabs'] < 10]
    print(f'  {lab}: ' + '; '.join(row))
    near = [f'{s}: {c(E[key], lab, s, "lv36e")["medabs"]:.1f}' for s in shs if nxt(s) < 15]
    print(f'  {lab}, the settings within 15 years before a passing: ' + ', '.join(near))
