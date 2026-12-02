"""H24, after the reports: the summary of the runs made with the programs as they stand now, computed from their
output files; what the text says of these runs is asserted here."""
import re, sys, ast
from collections import Counter, defaultdict
files = sys.argv[1:]
tot = 0; bycase = Counter(); mods = set(); fams = set(); mx = defaultdict(int); high = 0
p7 = Counter(); p7n = 0; p77 = Counter(); p77n = 0; allrun = defaultdict(lambda: [0, 0]); cst = Counter(); mix = defaultdict(int); exc = defaultdict(int)
for f in files:
    seen = 0
    for line in open(f):
        m = re.match(r'family (\S+) on Z_(\d+), seed (\d+): (\d+) multisets checked, no assertion failed; by the case found: (\{.*?\});', line)
        if m:
            seen += 1; n = int(m.group(2)); k = int(m.group(4)); d = ast.literal_eval(m.group(5)); tot += k; mods.add(n); fams.add(m.group(1)); fmod = n
            for c, v in d.items():
                bycase[c] += v
                if n % 7: p7[c] += v
                if n % 7 and n % 11: p77[c] += v
            if n % 7: p7n += k
            if n % 7 and n % 11: p77n += k
        m = re.match(r"   case (\S+): the largest \|N'\| (\d+) ; the largest \|T''\(B, i\)\| (\d+) ; the largest number at higher levels of 5 outside F_0 (\d+)", line)
        if m:
            mx[m.group(1)] = max(mx[m.group(1)], int(m.group(2)))
            if m.group(1) == 'E+': high = max(high, int(m.group(4)))
        m = re.match(r"   family all: (\d+) of the (\d+) structures", line)
        if m: allrun[fmod][0] += int(m.group(1)); allrun[fmod][1] += int(m.group(2))
        m = re.match(r"   case C, Statement 4c: (\d+) multisets, (\d+) of them with a live level of 5 below i; the largest number of signings outside F_0 at divisors with a lower live level of 5: (\d+) ; the largest \|N'\| without a live level below: (\d+)", line)
        if m:
            cst['n'] += int(m.group(1)); cst['low'] += int(m.group(2)); cst['mix'] = max(cst['mix'], int(m.group(3))); cst['nolow'] = max(cst['nolow'], int(m.group(4)))
        m = re.match(r"   structure (.*): the largest number of signings outside F_0 at divisors with the lower live level of 5 met (\d+) \(allowed: (\d+)\)", line)
        if m: mix[(m.group(1), int(m.group(3)))] = max(mix[(m.group(1), int(m.group(3)))], int(m.group(2)))
        m = re.match(r"   exception (.*): the largest \|T''\| met (\d+) ", line)
        if m: exc[m.group(1)] = max(exc[m.group(1)], int(m.group(2)))
    assert seen == 1, (f, seen)
assert sum(bycase.values()) == tot
names = {'no5': 'no pure signing at any level', 'heavy': 'heavy (only counted)'}
def cases(d): return '; '.join('%s: %d' % (names.get(c, c), d[c]) for c in sorted(d, key=lambda c: -d[c]))
EIGHT = {'E24', 'E+', 'O24', 'M', 'V', 'C5', 'C', 'no5'}
assert EIGHT <= set(p7), sorted(set(p7))                       # on moduli prime to 7 every case of Statement 6 (a), (b) occurs
for n in allrun: assert allrun[n][0] == allrun[n][1] == 661 - 13, (n, allrun[n])
assert all(a == 280 or a == 420 for (nm, a) in mix), mix         # the program as it stands allows 280 and 420
assert cst['nolow'] <= 3736 and mx.get('C', 0) <= 16252 and max(v for c, v in mx.items() if c != 'heavy') <= 17440
print('**In all (computed by `summary3.py` from the %d output files above):** %d multisets checked in %d families on the moduli %s, no assertion failed. By the case found: %s.' % (len(files), tot, len(fams), ', '.join(str(x) for x in sorted(mods)), cases(bycase)))
print()
print('The family `all` built each of the 648 structures that are not heavy once on each of the moduli %s. On the moduli prime to 7 (%s): %d multisets, by the case found: %s; every case of Statement 6 (a), (b) is among them, and "at most 15392" is asserted for each multiset. On the modulus prime to 77 (%s): %d multisets, by the case found: %s, with "at most 15384" asserted for each.' % (', '.join(str(n) for n in sorted(allrun)), ', '.join(str(x) for x in sorted(mods) if x % 7), p7n, cases(p7), ', '.join(str(x) for x in sorted(mods) if x % 7 and x % 11), p77n, cases(p77)))
print()
print('The largest |N′| met, by case: %s.' % '; '.join('%s: %d' % (names.get(c, c), mx[c]) for c in sorted(mx, key=lambda c: -mx[c]) if c != 'heavy'))
print()
print('Case C (Statement 4c): %d multisets, %d of them with a live level of 5 below i; the largest number of signings at divisors with a lower live level of 5 that was met: %d; the largest |N′| met without a live level below i: %d (Statement 4c allows 3736). Case C5: the largest |X_j| met: %s. Case E⁺: the largest number of signings outside F_0 at divisors with a higher exponent of 5: %d. The largest |T″(B, i)| met: %s.' % (cst['n'], cst['low'], cst['mix'], cst['nolow'], '; '.join('%s: %d (allowed now: %d)' % (k[0], v, k[1]) for k, v in sorted(mix.items())), high, '; '.join('%s: %d' % (k, v) for k, v in sorted(exc.items()))))
