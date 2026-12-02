"""H24: the summary of the test runs, computed from their output files (no number of it is typed), and the claims
that the text makes about the runs, asserted against the same files."""
import re, sys, ast
from collections import Counter, defaultdict
tot = 0; bycase = Counter(); mx = defaultdict(int); mxt = defaultdict(int); mxh = defaultdict(int); bey = defaultdict(int); exc = defaultdict(int); files = sys.argv[1:]
mix = defaultdict(int); met = {}; perfile = {}; fams = set(); mods = set(); allrun = (0, 0); filemod = {}
for f in files:
    for line in open(f):
        m = re.match(r'family (\S+) on Z_(\d+), seed (\d+): (\d+) multisets checked, no assertion failed; by the case found: (\{.*?\});', line)
        if m:
            tot += int(m.group(4)); fams.add(m.group(1)); mods.add(int(m.group(2))); filemod[f] = int(m.group(2))
            for c, k in ast.literal_eval(m.group(5)).items(): bycase[c] += k
        m = re.match(r"   case (\S+): the largest \|N'\| (\d+) ; the largest \|T''\(B, i\)\| (\d+) ; the largest number at higher levels of 5 outside F_0 (\d+)(?: ; the largest \|N'\| - Tool 1: (\d+))?", line)
        if m:
            c = m.group(1); mx[c] = max(mx[c], int(m.group(2))); mxt[c] = max(mxt[c], int(m.group(3))); mxh[c] = max(mxh[c], int(m.group(4)))
            if c != 'heavy': perfile[f] = max(perfile.get(f, 0), int(m.group(2)))
            if m.group(5): bey[c] = max(bey[c], int(m.group(5)))
        m = re.match(r"   family all: (\d+) of the (\d+) structures of the table that are not heavy were built", line)
        if m: allrun = (allrun[0] + int(m.group(1)), allrun[1] + int(m.group(2)))
        m = re.match(r"   exception (.*): the largest \|T''\| met (\d+) ", line)
        if m: exc[m.group(1)] = max(exc[m.group(1)], int(m.group(2)))
        m = re.match(r"   structure (.*): the largest number of signings outside F_0 at divisors with the lower live level of 5 met (\d+) \(allowed: (\d+)\)", line)
        if m: mix[(m.group(1), int(m.group(3)))] = max(mix[(m.group(1), int(m.group(3)))], int(m.group(2)))
        m = re.match(r"   structure (.*): bound (\d+) ; the largest \|N'\| met (\d+)", line)
        if m:
            k = (m.group(1), int(m.group(2)), f); met[k] = max(met.get(k, 0), int(m.group(3)))
assert sum(bycase.values()) == tot
assert allrun[0] == allrun[1] == 661 - 13, allrun          # the family `all` reached every structure that is not heavy
assert len(fams) == 10 and mods == {175, 275, 875, 1225, 1925, 2275}, (fams, mods)      # what part 0 says of the runs
names = {'no5': 'no pure signing at any level', 'heavy': 'heavy (only counted)'}
print('**In all (computed by `summary.py` from the %d output files above):** %d multisets checked in %d families on the moduli %s, no assertion failed. By the case found: %s.' % (len(files), tot, len(fams), ', '.join(str(x) for x in sorted(mods)), '; '.join('%s: %d' % (names.get(c, c), bycase[c]) for c in sorted(bycase, key=lambda c: -bycase[c]))))
print()
print('The family `all` built each of the %d structures of the table that are not heavy once (661 less the 13 heavy lists), and for each the program asserted that the level built is the lowest level with a pure signing, that the structure found is the one built with its case, and all clauses of that case.' % allrun[0])
print()
print('The largest |N′| met, by case: %s. The largest |N′| of a multiset that is not heavy: %d.' % ('; '.join('%s: %d' % (names.get(c, c), mx[c]) for c in sorted(mx, key=lambda c: -mx[c]) if c != 'heavy'), max(v for c, v in mx.items() if c != 'heavy')))
print()
print('The largest |T″(B, i)| met, by structure (Statement 2 (c): at most 12, 12, 8, 8, and 16 for N24\'s Lemma O24; Statement 3 (d): at most 68): %s. In case M outside these structures, in case E⁺ outside the last, and in cases V and C5 the program asserts that T″(B, i) is empty.' % '; '.join('%s: %d' % (k, v) for k, v in sorted(exc.items())))
print()
print('Case E⁺: the largest number of signings outside F_0 at divisors with a higher exponent of 5 that was met: %d. Case C5: the largest |X_j| met: %s. Case C: the largest |N′(B)| − P(S) met: %d (the proof allows 14572).' % (mxh.get('E+', 0), '; '.join('%s: %d (Statement 4b allows %d)' % (k[0], v, k[1]) for k, v in sorted(mix.items())), bey.get('C', 0)))
print()
print('Case E24, the structures with the largest bounds in the run of the family `top` on Z_1925, where the modulus has 7 and 11 (bound of N24\'s Lemma E24; the largest |N′| met): ' + '; '.join('%s: bound %d, met %d%s' % (k[0].replace(' ; classes outside (2) in 1 group', ' with a class of two outside'), k[1], met[k], ' (the bound is met)' if met[k] == k[1] else '') for k in sorted([k for k in met if 'top-1925' in k[2]], key=lambda k: -k[1])[:6]) + '.')
# ---- the claims of the text about the runs ----
want = {'(13,3,1^3)+(1^5) ; nothing outside': 12, '(13,1^4)+(3,1^4) ; nothing outside': 12, '(13,1^4)+(1^5) ; classes outside (2) in 1 group': 8,
        '(1^5)+(1^5) ; classes outside (14) in 1 group': 8, '(2^5) ; classes outside (14) in 1 group': 68}
for k, v in want.items(): assert exc.get(k) == v, ('T\'\' attained?', k, exc.get(k))
assert all(v > 0 for v in mix.values()) and len(mix) == 2, mix
assert mx['E24'] == 17440 == max(v for c, v in mx.items() if c != 'heavy')
t1925 = [f for f in files if 'top-1925' in f]; t175 = [f for f in files if 'top-175' in f]; t275 = [f for f in files if 'top-275' in f]
assert len(t1925) == 1 and len(t175) == 1 and len(t275) == 1
for nm, b in (('(6,4^4) ; classes outside (2) in 1 group', 17440), ('(6^2,4^2,2) ; classes outside (2) in 1 group', 16456), ('(8,4^3,2) ; classes outside (2) in 1 group', 16392)):
    assert met.get((nm, b, t1925[0])) == b, ('attained?', nm, b)
assert perfile[t175[0]] == 17432 and perfile[t275[0]] == 15392, (perfile[t175[0]], perfile[t275[0]])
assert len(filemod) == len(files)
for f in files:                                   # Statement 6 (e), held against every run
    if filemod[f] % 11: assert perfile.get(f, 0) <= 17432, (f, perfile.get(f))
    if filemod[f] % 7: assert perfile.get(f, 0) <= 15392, (f, perfile.get(f))
no11 = sum(1 for f in files if filemod[f] % 11); no7 = sum(1 for f in files if filemod[f] % 7)
print()
print('Asserted by `summary.py` on these files: 12, 12, 8, 8 and 68 are met as |T″(B, i)| for their five structures; signings of X_j are met for both structures of case C5; 17440, 16456, 16392 are met for their three structures on Z_1925; the largest |N′| of the run on Z_175 is 17432 and of the run on Z_275 is 15392; in the %d runs on moduli prime to 11 nothing that is not heavy has more than 17432, in the %d on a modulus prime to 7 not more than 15392 (Statement 6 (e)); nothing that is not heavy has more than 17440.' % (no11, no7))
