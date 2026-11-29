"""the kind 'y' of the built family alone (see addy.py), on Z_105, Z_315, Z_525, Z_735: all assertions of t12test.py;
usage: t12y.py SEED SECONDS [y|z]   (z: see addz.py)"""
import sys, random, time
import t12test as T
class R(random.Random):
    def choice(self, seq):
        return KIND if ('y' in seq and 'e1' in seq) else super().choice(seq)
KIND = sys.argv[3] if len(sys.argv) > 3 else 'y'; MODS = (105, 315, 525, 735) if KIND == 'y' else (75, 225, 525, 675)
rng = R(int(sys.argv[1])); t0 = time.time(); k = 0
while time.time() - t0 < float(sys.argv[2]):
    for n in MODS:
        k += 1; T.analyse(T.gen_fam(n, rng), n, deep=(k % 4 == 0))
T.report("the kind '%s' alone (split (8,2,2); both ten-element multisets with the %s kind of N'), about 3 in 10 with one residue redrawn; moduli %s" % (KIND, 'third' if KIND == 'y' else 'second', ', '.join(str(n) for n in MODS)))
print('seconds: %.0f' % (time.time() - t0))
