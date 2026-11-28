"""Totals of the test runs, read from the out_*.txt files of this folder (only runs that printed their summary)."""
import glob, re
from collections import Counter
from fractions import Fraction as Fr
tot = Counter(); runs = []; maxH = {}; fails = 0; s11 = []
for fn in sorted(glob.glob('out_*.txt')):
    txt = open(fn).read()
    if 'FAILURES:' not in txt: print(f"(no summary in {fn}: not counted)"); continue
    nf = int(re.search(r'FAILURES: (\d+)', txt).group(1)); fails += nf + txt.count('FAIL (') + txt.count('FAIL ACC') + txt.count('FAIL T')
    args = re.search(r"args: (\[.*?\])", txt).group(1)
    if fn.startswith('out_s11'):
        d = int(re.search(r'  decorations: (\d+)', txt).group(1)); big = re.search(r'largest K_other: (\S+) = (\S+)', txt)
        els = [int(x) for x in re.findall(r'  elements (\d+):', txt)]
        eqT = re.search(r'\[T\] with equality: (\d+)', txt); eqA = re.search(r'\[ACC\] with equality: (\d+)', txt)
        s11.append((fn, args, d, max(els), big.group(1), big.group(2), re.search(r'SQ\(P\) = (\S+)', txt).group(1), eqT.group(1) if eqT else '0', eqA.group(1) if eqA else '0', nf))
        continue
    c = Counter()
    for k, v in re.findall(r'^  (.+?): (\d+)$', txt, flags=re.M): c[k] += int(v)
    sizes = re.search(r'sizes \(elements: decorations\): (\[.*\])', txt)
    mx = max(a for a, b in eval(sizes.group(1))) if sizes else None
    runs.append((fn, args, c['decorations with a marked pair'], c['prime parts'], mx, nf)); tot.update(c)
    for p, case, frac in re.findall(r"largest part/f_p under H, \(p, case\) = \((\d+), '(\w+)'\): (\S+) =", txt):
        fr = Fr(frac); key = (int(p), case)
        if fr > maxH.get(key, Fr(-1)): maxH[key] = fr
print("runs of atest.py / atarget.py (file, arguments, decorations with a marked pair, prime parts, largest number of elements, failures):")
for r in runs: print("  ", r)
print("totals:")
for k in sorted(tot): print(f"   {k}: {tot[k]}")
H = sum(v for k, v in tot.items() if k.startswith('case') and 'H holds' in k)
Hc = sum(v for k, v in tot.items() if k.startswith('case') and 'composite' in k)
print(f"   prime parts under the hypothesis of Lemma 3: {H}, of them through a composite e: {Hc}")
for k in sorted(maxH): print(f"   largest part_p/f_p under the hypothesis of Lemma 3, (p, case) = {k}: {maxH[k]} = {float(maxH[k]):.6f}   (bound 137/240 = 0.570833)")
print("runs of as11.py (file, arguments, decorations, largest number of elements, largest K_other, SQ(P), [T] equalities, [ACC] equalities, failures):")
for r in s11: print("  ", r)
print("ALL FAILURES:", fails)
