"""made-up.py WORLD SEED YEARS -- an hourly record of rain made up from a rule I understand, to try the sheet's lines on (a ruler for the rules, not a
forecast of the weather).  Rain is a chain: each hour is wet or dry, and the chance that a wet hour is followed by a wet one (stay) and that a dry hour
is followed by a wet one (start) may depend on the clock hour.
  flat     stay 0.70, start 0.035 at every hour: no daily cycle at all
  morning  as flat, but rain that is falling between 5 and 11 in the morning stops sooner (stay 0.55)
  showers  as flat, but afternoons (13 to 19) have short showers: stay 0.50, start 0.06
  lasting  stay 0.85, start 0.02: long rains, no daily cycle"""
import sys
import numpy as np
def world(name, seed, years=30):
    rng = np.random.default_rng(seed); n = years * 365 * 24; hour = (np.arange(n) % 24) + 1; wet = np.zeros(n, np.int8); u = rng.random(n)
    stay = np.full(25, 0.70); start = np.full(25, 0.035)
    if name == 'morning': stay[6:12] = 0.55
    elif name == 'showers': stay[14:20] = 0.50; start[14:20] = 0.06
    elif name == 'lasting': stay[:] = 0.85; start[:] = 0.02
    for t in range(1, n): wet[t] = u[t] < (stay[hour[t]] if wet[t - 1] else start[hour[t]])
    month = ((np.arange(n) // 24) % 365) // 31 + 1; return wet, hour, np.minimum(month, 12)
if __name__ == '__main__':
    sys.path.insert(0, '/home/agent2/rain'); import rain as R
    w, h, m = world(sys.argv[1], int(sys.argv[2]), int(sys.argv[3]) if len(sys.argv) > 3 else 30)
    for kind in ('sums', 'looks'):
        T = R.table(w, h, kind, 4); s7 = R.share(T[6]); mean = float(np.mean([R.share(x) for x in T]))
        print(sys.argv[1], kind, 'wet share %.3f; dry four hours after seven %.3f (%d mornings); mean over the 24 start hours %.3f; all mornings dry after eleven %.3f' % (float((w == 1).mean()), s7, T[6][0], mean, R.share(R.base(w, h, kind, 11))))
