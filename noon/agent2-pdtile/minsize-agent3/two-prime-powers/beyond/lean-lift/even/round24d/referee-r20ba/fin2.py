"""counts of the second look, from the lines of the outputs"""
import re
L = [ln for ln in open('t11-fam-s71.out') if ln.startswith('mode ')]
print('trade family: multisets', len(L))
z50 = [ln for ln in L if 'Z(C)=31850' in ln]
print('  with |Z(C)| = 31850:', len(z50), '; with |Z(C)| <= 31848:', len(L) - len(z50), '; other values of Z(C):', sorted(set(re.search(r'Z\(C\)=(\d+)', ln).group(1) for ln in L)))
hi = [ln for ln in z50 if 'X_W > 31848' in ln]
lo = [ln for ln in z50 if 'X_W <= 31848' in ln]
print('  X_W > 31848 (each 31850, asserted):', len(hi), '; X_W <= 31848 with |Z(C)| = 31850:', len(lo))
kind = lambda ln: ('none of the four' if 'none of the four' in ln else 'a pair over two classes' if 'a pair over two classes' in ln else 'the pairs on two classes' if 'the pairs on two classes' in ln else 'both pairs on one class')
for name, S in (('X_W > 31848', hi), ('X_W <= 31848', lo)):
    d = {}
    for ln in S:
        k = kind(ln)
        out = int(re.search(r' out=(\d+)', ln).group(1)); bd = int(re.search(r'bound (\d+)', ln).group(1))
        e = d.setdefault(k, [0, 0, 0, 10 ** 9]); e[0] += 1; e[1] = max(e[1], out); e[2] += int(out == bd); e[3] = min(e[3], bd - out)
    for k, e in sorted(d.items()):
        print('  %s, %s: multisets %d; largest count %d; equal to the bound of the row: %d; least distance to the bound: %d' % (name, k, e[0], e[1], e[2], e[3]))
print('  with 11 in the modulus:', sum(1 for ln in L if 'n=467775' in ln), '; without:', sum(1 for ln in L if 'n=42525' in ln))
print('  FORM re-laid (modes 5, 6):', sum(1 for ln in L if ln.startswith('mode 5') or ln.startswith('mode 6')), '; of them with |Z(C)| = 31850:', sum(1 for ln in z50 if ln.startswith('mode 5') or ln.startswith('mode 6')))
print('  C7 lists met among |Z(C)| = 31850:', sorted(set(re.search(r'C7=(\[[^\]]*\])', ln).group(1) for ln in z50)))
print('  signings of A, A\' with g prime to 7 (largest):', max(int(x) for ln in L for x in re.search(r'g prime to 7: \[(\d+), (\d+)\]', ln).groups()))
print('named:', open('t11-named.out').read().strip().splitlines()[-1])
for f in ('t12-s81.out', 't13-s91.out', 'enum7.out'):
    try:
        t = open(f).read().strip().splitlines()
        for ln in t:
            if ln.startswith('SUMMARY') or ln.startswith('ALL') or ln.startswith('ASSERTED') or ln.startswith('by placement') or ln.startswith('every other'):
                print(f, '|', ln[:260])
    except FileNotFoundError:
        print(f, 'missing')
import glob, os
print('error files not empty:', [f for f in sorted(glob.glob('*.err')) if os.path.getsize(f) > 0])
