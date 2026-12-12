# why2b.py: THE RUN OF THE SHEET (sheet/expectations-why.md): the four models of hybrid.py fitted to Adams's own 29 figures,
# at his two distances; the same least squares, eccentricity up to 0.20, the same nine starts for each.
#   why2b.py -> why2b.out
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hybrid import *
lines = []; R = {}
def out(s=''):
    print(s, flush=True); lines.append(s)
for hyp in (1, 2):
    Wk = W2(list(EARLY_V), 7.0, hyp); Hm = Hy(Wk)
    out(f"hypothesis {hyp} (a' = {Wk.ap:.2f}), Adams's own 29 figures, errors 7 and 1.5 seconds, eccentricity up to 0.20: model, chi-square, the planet on 1 January 1847 (degrees from Neptune), e, mass (Neptunes), leftovers rms on the old sightings and on the three-year figures (seconds of true longitude), (the chi-squares reached from the nine starts)")
    for kind, name in (('A', 'his formulas'), ('B', 'exact gravity to the first power of the eccentricity'), ('C', 'his formulas plus what exact gravity has beyond the first power'), ('D', 'exact gravity')):
        c, place, e, mN, p, allc = Hm.fit(kind, Wk.y9, starts_near(Wk)); r = Hm.resid(kind, p, Wk.y9) / Wk.w / Wk.fac; R[hyp, kind] = place
        out(f'    {kind} ({name}): {c:7.2f}  {place:+7.2f}  {e:.3f}  {mN:5.2f}   {np.sqrt((r[:8]**2).mean()):.2f} {np.sqrt((r[8:]**2).mean()):.2f}   {allc}')
v = lambda b: 'HELD' if b else 'FAILED'; mid1 = (R[1, 'A'] + R[1, 'D']) / 2; mid2 = (R[2, 'A'] + R[2, 'D']) / 2
out(f'W1: {v(R[1, "C"] < 0)}. C at the first distance: {R[1, "C"]:+.2f} (the line: behind Neptune)')
out(f'W2: {v(R[1, "B"] > 0)}. B at the first distance: {R[1, "B"]:+.2f} (the line: ahead of Neptune)')
out(f'W3: {v(abs(R[1, "C"] - R[1, "D"]) < abs(R[1, "C"] - R[1, "A"]))}. C stands {R[1, "C"] - R[1, "D"]:+.2f} from D ({R[1, "D"]:+.2f}) and {R[1, "C"] - R[1, "A"]:+.2f} from A ({R[1, "A"]:+.2f}) (the line: nearer D)')
out(f'W4: {v(abs(R[1, "B"] - R[1, "A"]) < abs(R[1, "B"] - R[1, "D"]))}. B stands {R[1, "B"] - R[1, "A"]:+.2f} from A and {R[1, "B"] - R[1, "D"]:+.2f} from D (the line: nearer A)')
out(f'W5: {v(abs(R[2, "C"] - R[2, "D"]) < abs(R[2, "C"] - R[2, "A"]) and abs(R[2, "B"] - R[2, "A"]) < abs(R[2, "B"] - R[2, "D"]))}. At the second distance C stands {R[2, "C"] - R[2, "D"]:+.2f} from D ({R[2, "D"]:+.2f}) and {R[2, "C"] - R[2, "A"]:+.2f} from A ({R[2, "A"]:+.2f}); B {R[2, "B"] - R[2, "A"]:+.2f} from A and {R[2, "B"] - R[2, "D"]:+.2f} from D (the line: C nearer D and B nearer A)')
open(os.path.expanduser('~/series/why/why2b.out'), 'w').write('\n'.join(lines) + '\n')
