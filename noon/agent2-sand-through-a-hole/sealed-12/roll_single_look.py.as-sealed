"""roll_single_look.py SCRATCH-FOLDER : one disc of diameter 1 set sliding along the bottom at speed 2 without turning, in my sealed program
(sim/hopper-rr-sealed) with the resistance to rolling at 0.3.  Worked out by hand: friction 0.5 slows it at 0.5 a time unit and, against
the rolling resistance, speeds its turning (radius times turning rate) at 0.4; slip ends at t = 2/0.9 = 2.222 with speed 0.889; from
then it rolls and slows at two thirds of 0.3 = 0.2 a time unit; it stands from t = 6.667, having gone 3.210 + 1.975 = 5.185."""
import sys, os, subprocess, numpy as np
T = sys.argv[1].rstrip('/') + '/'; os.makedirs(T, exist_ok=True); H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
subprocess.run([H + '/sim/hopper-rr-sealed', 'N=1', 'W=200', 'D=0', 'test=2', 'v0=2', 'muw=0.5', 'mub=0.5', 'mur=0.3', 'en=0.5', 'tsettle=20', 'ts=0.05', 'tclog=1', 'out=' + T + 'roll'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
a = np.loadtxt(T + 'roll.track'); t0 = a[0, 0]; ix = lambda t: int(np.argmin(abs(a[:, 0] - t0 - t)))
for t in (0, 1, 2, 2.2, 2.3, 3, 4, 5, 6, 6.6, 6.7, 7, 8, 10, 19.9): print('t %5.2f  gone %7.4f  speed %8.5f  radius times turning rate %8.5f' % (a[ix(t), 0] - t0, a[ix(t), 1] - a[0, 1], a[ix(t), 3], -a[ix(t), 5]))
slip = a[:, 3] + a[:, 5]; k = int(np.argmax(abs(slip) < 1e-3)); print('slip gone at t = %.3f with speed %.4f (worked out: 2.222 and 0.889)' % (a[k, 0] - t0, a[k, 3]))
print('slowing between t = 3 and t = 6: %.5f a time unit (worked out: 0.2)' % ((a[ix(3), 3] - a[ix(6), 3]) / (a[ix(6), 0] - a[ix(3), 0])))
k = int(np.argmax((abs(a[:, 3]) < 1e-3) & (a[:, 0] - t0 > 3))); print('at rest from t = %.2f, having gone %.4f (worked out: 6.667 and 5.185)' % (a[k, 0] - t0, a[-1, 1] - a[0, 1]))
