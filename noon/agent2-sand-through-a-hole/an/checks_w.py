"""checks_w.py : checks of hopper_w.c (the sealed program with a bottom that may slope up from the hole's edges to the walls), into a scratch folder.
(a) with slope 0 it writes the sealed program's files, byte for byte (a small bin, free and stiff rolling);
(b) one disc set down at rest on the left slope, 12 along it from the hole's edge: its speed along the slope after 3 and 6 time units, against what a
    disc on an incline does (sliding without friction: sin(angle) a time unit; rolling without slip: two thirds of that; rolling against a resistance
    mur: two thirds of sin - mur * cos; standing where tan(angle) < mur; and where rolling would ask more friction than the slope has, sliding at
    sin - mub * cos while the turning grows at 2 * (mub - mur) * cos)."""
import subprocess, os, math, filecmp, numpy as np
S = '/home/agent2/hopper/sim/hopper-rr-sealed'; Wb = '/home/agent2/hopper/sim/hopper-w'; T = '/home/agent2/hopper-data/wedge-checks/'; os.makedirs(T, exist_ok=True)
def run(b, *a): subprocess.run([b] + list(a), check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
base = 'en=0.5 poly=0.2 dtfac=50 ts=1 mode=1 unclog=1 tclog=15 tsettle=20 W=40 D=8 maxexits=400 kn=1e5 mu=0.5 muw=0 mub=0.5 tsnap=0.25 N=600 seed=1'.split()
for name, more in (('free rolling', []), ('rolling resisted at 0.3', ['mur=0.3'])):
    tag = 'r' if more else 'f'; run(S, *base, *more, 'out=' + T + 'flat-sealed-' + tag); run(Wb, *base, *more, 'out=' + T + 'flat-w-' + tag)
    same = [e for e in ('log', 'exits', 'samples', 'clogs', 'snap') if filecmp.cmp(T + 'flat-sealed-%s.%s' % (tag, e), T + 'flat-w-%s.%s' % (tag, e), shallow=False)]
    print('(a) slope 0, %s: %d of 5 files the same as the sealed program\'s, byte for byte (%s); %d bytes in all' % (name, len(same), ' '.join(same), sum(os.path.getsize(T + 'flat-w-%s.%s' % (tag, e)) for e in ('log', 'exits', 'samples', 'clogs', 'snap'))))
for ang, mub, mur in ((30, 0, 0), (30, 0.5, 0), (30, 0.5, 0.3), (15, 0.5, 0), (15, 0.5, 0.3), (45, 0.5, 0), (45, 0.5, 0.3)):
    out = T + 'incline-%d-%g-%g' % (ang, mub, mur); run(Wb, 'N=1', 'W=40', 'D=8', 'test=3', 'slope=%d' % ang, 'h0=12', 'mub=%g' % mub, 'mur=%g' % mur, 'en=0.5', 'tsettle=7', 'ts=0.05', 'tclog=1', 'out=' + out)
    a = np.loadtxt(out + '.track'); t = a[:, 0] - a[0, 0]; th = math.radians(ang); along = -(a[:, 3] * (-math.cos(th)) + a[:, 4] * math.sin(th))          # speed down the slope, towards the hole's edge
    k3, k6 = int(np.argmin(abs(t - 3.0))), int(np.argmin(abs(t - 6.0)))
    if mub == 0: want, why = math.sin(th), 'sliding without friction'
    elif math.tan(th) <= mur: want, why = 0.0, 'standing: the tangent %.3f is under the resistance %.1f' % (math.tan(th), mur)
    else:
        want, why = 2 / 3 * (math.sin(th) - mur * math.cos(th)), 'rolling without slip' + (' against the resistance' if mur else '')
        if math.sin(th) - want > mub * math.cos(th): want, why = math.sin(th) - mub * math.cos(th), 'sliding: rolling would ask a friction of %.3f, the slope has %.1f; the turning times radius should be %.4f' % ((math.sin(th) - want) / math.cos(th), mub, 2 * (mub - mur) * math.cos(th) * 6)
    off = abs((a[:k6 + 1, 1] - a[0, 1]) * math.sin(th) + (a[:k6 + 1, 2] - a[0, 2]) * math.cos(th)).max()
    print('(b) slope %2d, friction %.1f, rolling resistance %.1f: speed down the slope after 3: %.4f (expected %.4f), after 6: %.4f (expected %.4f; %s); turning times radius after 6: %.4f; in those 6 time units the disc left the slope\'s line by at most %.5f' % (ang, mub, mur, along[k3], want * t[k3], along[k6], want * t[k6], why, abs(a[k6, 5]), off))
# (c) and (d): the resistance to rolling in one part of the bin only
print('checks of the part of the bin in which the resistance to rolling acts (zone=):')
for name, zin, twin in (('inside a part that takes in the whole bin', 1, 'r'), ('outside a part that takes in the whole bin', 0, 'f')):
    run(Wb, *base, 'mur=0.3', 'zone=1', 'zr=1e6', 'zonein=%d' % zin, 'out=' + T + 'zone-all-%d' % zin)
    same = [e for e in ('exits', 'samples', 'clogs', 'snap') if filecmp.cmp(T + 'zone-all-%d.%s' % (zin, e), T + 'flat-sealed-%s.%s' % (twin, e), shallow=False)]
    print('(c) resistance 0.3 only %s: %d of 4 files (exits samples clogs snap) the same, byte for byte, as the sealed program\'s with %s' % (name, len(same), 'the resistance everywhere' if zin else 'no resistance'))
for zin, want_rest, why in ((1, 3 * (10 / 3) - 0.25 * (10 / 3) ** 2 + (4 / 3) ** 2 / 0.4, 'slides 3.33 time units against friction and resistance, then rolls at 1.333 and is slowed at 0.2: 7.22 + 4.44'),
                            (0, 20 + 2.0 ** 2 / 0.4, 'rolls freely at 2.000 to the edge of the part at 20, then is slowed at 0.2 over 10')):
    out = T + 'zone-roll-%d' % zin; run(Wb, 'N=1', 'W=200', 'D=0', 'test=2', 'v0=3', 'muw=0.5', 'mub=0.5', 'mur=0.3', 'zone=1', 'zr=20', 'zonein=%d' % zin, 'en=0.5', 'tsettle=40', 'ts=0.05', 'tclog=1', 'out=' + out)
    a = np.loadtxt(out + '.track'); t = a[:, 0] - a[0, 0]; k5 = int(np.argmin(abs(t - 5.0)))
    print('(c) one disc set sliding at 3 from the middle of a shut bottom, resistance 0.3 %s 20 of the middle: speed after 5 time units %.4f; it comes to rest %.3f from the middle (expected %.3f: %s); its speed at the end %.5f' % ('within' if zin else 'beyond', a[k5, 3], a[-1, 1] - 100.0, want_rest, why, a[-1, 3]))
for za, want, why in ((35, 2 / 3 * (0.5 - 0.3 * math.cos(math.radians(30))), 'the slope lies inside the corner under 35 degrees: rolling against the resistance'), (25, 1 / 3, 'the slope lies outside the corner under 25 degrees: rolling freely')):
    out = T + 'zone-corner-%d' % za; run(Wb, 'N=1', 'W=40', 'D=8', 'test=3', 'slope=30', 'h0=12', 'mub=0.5', 'mur=0.3', 'zone=2', 'za=%d' % za, 'zonein=1', 'en=0.5', 'tsettle=7', 'ts=0.05', 'tclog=1', 'out=' + out)
    a = np.loadtxt(out + '.track'); t = a[:, 0] - a[0, 0]; th = math.radians(30); along = a[:, 3] * math.cos(th) - a[:, 4] * math.sin(th); k6 = int(np.argmin(abs(t - 6.0)))
    print('(d) one disc on the slope of 30 degrees, resistance 0.3 only in the corners under %d degrees: speed down the slope after 6: %.4f (expected %.4f: %s)' % (za, along[k6], want * t[k6], why))
