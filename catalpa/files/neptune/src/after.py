# after.py: looks at the runs' tables AFTERWARDS (none of this is on the sealed sheet).
import csv, numpy as np
from collections import defaultdict
def load(path):
    d = defaultdict(list)
    for r in csv.DictReader(open(path), delimiter='\t'): d[(r['label'], float(r['shift']), r['family'])].append(r)
    return d
H = load('out/real-hist.tsv'); F = load('out/real-fwd.tsv'); B = load('out/real-back.tsv')
off = lambda rs: np.array([float(r['off']) for r in rs if int(r['draw']) >= 0])
nn = lambda rs: [r for r in rs if int(r['draw']) < 0][0]
print('(a) The two men\'s own places against the drawings (Herschel, Outlines of Astronomy, 1858, article 768: Le Verrier 326 deg 0\', Adams 329 deg 19\', the planet 326 deg 52\' on 23 September 1846; Krajnovic 2016 has 325 deg 58\' and, for Adams\'s FIRST orbit, 328 deg 41\', against 326 deg 57\')')
LV, AD = (326 + 0/60) - (326 + 52/60), (329 + 19/60) - (326 + 52/60)
print(f'    Le Verrier\'s place: {LV:+.2f} degrees; Adams\'s (his second orbit): {AD:+.2f}')
def count(lab, fam, val):
    o = off(H[(lab, 0.0, fam)]); tail = int(np.sum(o >= val)) if val < 0 else int(np.sum(o >= val))
    return len(o), int(np.sum(np.abs(o) <= abs(val))), tail
for lab, fam, who, val in (('main', 'lv36', "Le Verrier's", LV), ('main', 'lv', "Le Verrier's, his range 35 to 38", LV), ('f1690', 'lv36', "Le Verrier's, with Flamsteed's 1690", LV), ('f1690', 'lv', "Le Verrier's, his range, with 1690", LV),
                            ('rich', 'lv36', "Le Verrier's, the richer watch", LV), ('rich', 'lv', "Le Verrier's, his range, the richer watch", LV), ('half', 'lv36', "Le Verrier's, errors halved", LV), ('double', 'lv36', "Le Verrier's, errors doubled", LV),
                            ('main', 'ad37', "Adams's", AD), ('double', 'ad37', "Adams's, errors doubled", AD)):
    n, near, tail = count(lab, fam, val)
    o = off(H[(lab, 0.0, fam)])
    print(f'    {lab:6s} {fam:5s} ({who}): of {n} drawings {near} come as near the planet as he did ({abs(val):.2f} degrees); {tail} lie at or beyond his place on its side ({"ahead of" if val > 0 else "nearer or ahead of"} {val:+.2f}); ahead of the planet at all: {int(np.sum(o > 0))}')
o1, o2 = off(H[('main', 0.0, 'lv36')]), off(H[('main', 0.0, 'ad37')])
print(f'    the two families on the same drawings: correlation {np.corrcoef(o1, o2)[0,1]:.3f}; ad37 less lv36 in the middle {np.median(o2 - o1):+.2f} degrees (the two men\'s places differed by {AD - LV:+.2f})')
print('(b) The answer WITHOUT noise, Le Verrier\'s distance (lv36), by the year predicted for (the watch ends five years before)')
row = []
for s in (-25, -20, -15, -10, -5): r = nn(B[('luck-back', float(s), 'lv36')]); row.append((1847 + s, float(r['off']), float(r['e']), float(r['mass'])))
for s in (0, 5, 10, 15, 20, 25, 30): r = nn(F[('luck-fwd', float(s), 'lv36')]); row.append((1847 + s, float(r['off']), float(r['e']), float(r['mass'])))
for y, o, e, m in row: print(f'    {y}: off {o:+6.1f} degrees; eccentricity {e:.3f}; mass {m:.2f} Neptunes')
print('    the same for a circle at the true distance (truec): ' + ', '.join(f'{1847+s}: {float(nn(B[("luck-back", float(s), "truec")])["off"]):+.1f}' for s in (-20, -15, -10, -5)) + ', ' + ', '.join(f'{1847+s}: {float(nn(F[("luck-fwd", float(s), "truec")])["off"]):+.1f}' for s in (0, 5, 10)))
print('(c) The orbits fitted without noise on Adams\'s watch, beside the two men\'s own (Krajnovic\'s table: Le Verrier a 36.15, e 0.10761, mass 0.00011 Suns; Adams a 37.25, e 0.12062, mass 0.00015; Neptune 0.0000515)')
for fam in ('lv36', 'ad37', 'lv', 'truee', 'free'):
    r = nn(H[('main', 0.0, fam)]); print(f'    {fam}: a {float(r["a"]):.2f}, e {float(r["e"]):.3f}, perihelion at {float(r["varpi"]):.0f} deg, mass {float(r["mass"]):.2f} Neptunes, off {float(r["off"]):+.2f}, chi-square {float(r["chi2"]):.2f} of {float(r["chi0"]):.0f}')
print(f'    the two men\'s masses in Neptunes: {0.00011/0.0000515:.2f} and {0.00015/0.0000515:.2f}')
print('(d) What the early sightings and the errors\' size do (lv36 and truee): label, off without noise, middle, spread, found within 5, beyond 30')
for lab in ('main', 'f1690', 'modern', 'rich', 'half', 'double'):
    for fam in ('lv36', 'truee'):
        rs = H[(lab, 0.0, fam)]; o = off(rs)
        print(f'    {lab:7s} {fam:5s}: {float(nn(rs)["off"]):+6.2f}  {np.median(o):+6.2f}  {(np.percentile(o,84)-np.percentile(o,16))/2:5.2f}  {np.mean(np.abs(o)<=5):.3f}  {np.mean(np.abs(o)>30):.3f}')
print('(e) Where the chi-square stands: the middle chi-square of the drawings (29 dates, 8 or 9 unknowns) by family, main setting')
for fam in ('lv36', 'ad37', 'lv', 'w36c', 'bode', 'truec', 'truee', 'truer', 'free'):
    rs = [r for r in H[('main', 0.0, fam)] if int(r['draw']) >= 0]; c = np.array([float(r['chi2']) for r in rs])
    print(f'    {fam:5s}: middle chi-square {np.median(c):6.1f}; without noise {float(nn(H[("main", 0.0, fam)])["chi2"]):7.2f}')

print('(f) Where the middle miss of lv36 is under ten degrees, by years from the last passing to the end of the three-year places (tau), both cycles')
CONJ = [1650.39, 1821.74, 1993.30]
tau = lambda sh: min(1842.0 + sh - c for c in CONJ if c <= 1842.0 + sh)
nxt = lambda sh: min([c - (1842.0 + sh) for c in CONJ if c > 1842.0 + sh] or [999])
for tab, lab, shs in ((B, 'luck-back', range(-170, 0, 5)), (F, 'luck-fwd', range(0, 171, 5))):
    row = []
    for sh in shs:
        o = np.abs(off(tab[(lab, float(sh), 'lv36')])); m = np.median(o)
        if m < 10: row.append(f'{sh} (tau {tau(sh):.0f}, next passing in {nxt(sh):.0f}: {m:.1f})')
    print(f'    {lab}: ' + '; '.join(row))
print('(g) Which way the watch leans about the distance (main setting, 400 drawings)')
fr = [r for r in H[('main', 0.0, 'free')] if int(r['draw']) >= 0]; af = np.array([float(r['a']) for r in fr])
lvr = [r for r in H[('main', 0.0, 'lv')] if int(r['draw']) >= 0]; al = np.array([float(r['a']) for r in lvr])
c36 = np.array([float(r['chi2']) for r in H[('main', 0.0, 'lv36')] if int(r['draw']) >= 0]); cte = np.array([float(r['chi2']) for r in H[('main', 0.0, 'truee')] if int(r['draw']) >= 0])
print(f'    no belief (28.5 to 60): the fitted distance is under 33 au in {np.mean(af < 33):.2f} of drawings, above 35 in {np.mean(af > 35):.2f}; middle {np.median(af):.1f}')
print(f'    the range 35 to 38: on 35 in {np.mean(np.abs(al - 35) < 0.01):.2f} of drawings, on 38 in {np.mean(np.abs(al - 38) < 0.01):.2f}')
print(f'    chi-square at 36.15 less chi-square at 30.07 (shape free in both), per drawing: middle {np.median(c36 - cte):+.2f}; 4 or more in {int(np.sum(c36 - cte >= 4))} of {len(c36)}')
print('(h) Rows without noise that are more than a degree off though the family holds the real orbit (a faultless watch that cannot tell orbits apart)')
for (lab, sh, fam), rs in sorted(F.items(), key=lambda x: (x[0][2], x[0][1])):
    if fam in ('truee', 'truer', 'free'):
        r = [q for q in rs if int(q['draw']) < 0][0]
        if abs(float(r['off'])) > 1.0: print(f'    {fam} shift {sh:g}: off {float(r["off"]):+.2f}, a {float(r["a"]):.2f}, e {float(r["e"]):.3f}, chi-square {float(r["chi2"]):.4f}')
print('(i) The circles at the wrong distance on the far side: shifts where the middle of the drawings is more than 90 degrees off, with the chi-square that no planet leaves there')
for fam in ('w36c', 'bode'):
    row = []
    for sh in range(0, 171, 5):
        rs = F[('luck-fwd', float(sh), fam)]; o = off(rs)
        if abs(np.median(o)) > 90: row.append(f'{sh} ({np.median([float(r["chi0"]) for r in rs if int(r["draw"]) >= 0]):.0f})')
    print(f'    {fam}: ' + ', '.join(row))
print('    chi-square with no planet at shift 0 and 40: ' + ', '.join(f'{np.median([float(r["chi0"]) for r in F[("luck-fwd", float(sh), "lv36")] if int(r["draw"]) >= 0]):.0f}' for sh in (0, 40)))
print('(j) How often made-up tries on the faultless watch land as far toward the planet (or beyond) as Adams\'s own figures put the answer (adams_watch.out: lv36 -2.95, ad37 -3.77, lv -2.24, truee +2.02, truec +5.42)')
for fam, val in (('lv36', -2.95), ('ad37', -3.77), ('lv', -2.24), ('truee', 2.02), ('truec', 5.42)):
    o = off(H[('main', 0.0, fam)]); print(f'    {fam}: {int(np.sum(o >= val))} of {len(o)} tries are at {val:+.2f} or further ahead; the tries\' middle {np.median(o):+.2f}, spread {(np.percentile(o,84)-np.percentile(o,16))/2:.2f}; the largest {o.max():+.2f}')
