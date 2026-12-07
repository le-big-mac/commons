"""checks.py : the sealed program's checks of itself, run again (into a scratch folder), with their figures.
(a) one disc dropped from a height of 5 onto the bottom: the heights of its lowest point at the top of each rebound;
(b) one disc set sliding along the bottom at speed 2 without turning: its speed and its turning rate times its radius later on;
(c) a column of 2,000 discs settled with the hole shut, between smooth walls and between rough ones: the bottom's force, the walls', the weight."""
import subprocess, os, numpy as np
B = '/home/agent2/hopper/sim/hopper-sealed'; T = '/home/agent2/hopper-data/checks/'; os.makedirs(T, exist_ok=True)
def run(*a): subprocess.run([B] + list(a), check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
run('N=1', 'W=20', 'D=0', 'test=1', 'h0=5', 'en=0.5', 'tsettle=30', 'ts=0.01', 'tclog=1', 'out=' + T + 'bounce')
a = np.loadtxt(T + 'bounce.track'); low = a[:, 2] - 0.5; pk = [i for i in range(1, len(low) - 1) if low[i] >= low[i - 1] and low[i] > low[i + 1] and low[i] > 1e-3]
print('(a) dropped from %.2f: tops of the rebounds %s; each over the one before: %s (0.25 if the restitution were the nominal 0.5; the square root of %.3f is %.3f)' % (low[0], ' '.join('%.4f' % low[i] for i in pk[:4]), ' '.join('%.4f' % (low[pk[k + 1]] / low[pk[k]]) for k in range(3)), low[pk[1]] / low[pk[0]], (low[pk[1]] / low[pk[0]]) ** 0.5))
run('N=1', 'W=200', 'D=0', 'test=2', 'v0=2', 'muw=0.5', 'tsettle=20', 'ts=0.05', 'tclog=1', 'out=' + T + 'roll')
a = np.loadtxt(T + 'roll.track'); t = a[:, 0] - a[0, 0]; k1, k2 = int(np.argmin(abs(t - 1.0))), int(np.argmin(abs(t - 10.0)))
print('(b) set sliding at 2: after 1 time unit speed %.4f, turning times radius %.4f; after 10: speed %.4f, turning times radius %.4f (two thirds of 2 is 1.3333; the slide should last 2/(3 * 0.5) = 1.33)' % (a[k1, 3], abs(a[k1, 5]), a[k2, 3], abs(a[k2, 5])))
for muw in ('0', '0.5'):
    run('N=2000', 'W=20', 'D=0', 'muw=' + muw, 'mub=0.5', 'tsettle=80', 'T=3', 'tclog=100', 'out=' + T + 'column' + muw)
    s = np.loadtxt(T + 'column%s.samples' % muw, ndmin=2)[-1]; print('(c) a settled column, 2,000 discs, 20 wide, about %.0f high, wall friction %s: the bottom carries %.1f, the walls %.1f, together %.1f; the weight is %.1f; the bottom\'s share %.3f' % (s[2], muw, s[4], s[5], s[4] + s[5], s[7], s[4] / s[7]))
