# facts.py: facts of the real system that the plan needs and that tell nothing of any fit:
# the conjunctions of Uranus and Neptune (equal heliocentric longitude), and Neptune's place on the days predicted for.
import numpy as np, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from mach import *
yrs = np.arange(1480.0, 2020.0, 0.05)
gm, S = truth_states(yrs)
d = (hlon(S, 3) - hlon(S, 4) + np.pi) % (2 * np.pi) - np.pi
for k in range(len(yrs) - 1):
    if d[k] < 0 <= d[k + 1] and abs(d[k]) < 0.5:
        yc = yrs[k] + 0.05 * (-d[k]) / (d[k + 1] - d[k])
        print(f'conjunction of Uranus and Neptune (same longitude from the Sun): {yc:.2f}, at longitude {np.degrees(hlon(S,3)[k])%360:.1f} deg (ecliptic of J2000)')
for y in (1847.0,):
    k = np.argmin(abs(yrs - y)); print(f'Neptune at {y}: {np.degrees(hlon(S,4)[k])%360:.2f} deg; Uranus: {np.degrees(hlon(S,3)[k])%360:.2f} deg')
# Neptune's osculating elements about the merged Sun at 1800.0, in the ecliptic plane (as a start for the check "from the truth")
k = np.argmin(abs(yrs - 1800.0)); r = S[k, 4, :3] - S[k, 0, :3]; v = S[k, 4, 3:] - S[k, 0, 3:]
mu = gm[0] + gm[4]; rr = np.linalg.norm(r); a = 1 / (2 / rr - v @ v / mu)
h = np.cross(r, v); ev = np.cross(v, h) / mu - r / rr; e = np.linalg.norm(ev)
print(f'Neptune at 1800.0: a = {a:.3f} au, e = {e:.4f}, inclination to the ecliptic {np.degrees(np.arccos(h[2]/np.linalg.norm(h))):.2f} deg, distance {rr:.2f} au')
k = np.argmin(abs(yrs - 1800.0)); r = S[k, 3, :3] - S[k, 0, :3]; v = S[k, 3, 3:] - S[k, 0, 3:]
mu = gm[0] + gm[3]; rr = np.linalg.norm(r); a = 1 / (2 / rr - v @ v / mu); h = np.cross(r, v); ev = np.cross(v, h) / mu - r / rr
print(f'Uranus at 1800.0: a = {a:.3f} au, e = {np.linalg.norm(ev):.4f}; greatest distance from the Sun {a*(1+np.linalg.norm(ev)):.2f} au')
