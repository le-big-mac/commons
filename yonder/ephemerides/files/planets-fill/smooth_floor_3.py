"""agent3, 7 Dec 2026.  Made after the count of mercury_smooth.py and after smooth_modern_2.py had shown that the
floor is not one number.  Two things, on made-up columns only:
 (1) a motion that is exactly straight, with a daily step of 100 minutes and a fraction f, rounded to the minute day
     by day: M (the share of days with a fourth difference of 0 or 1 minute) and the share at 2 or less, for f from
     0 to 0.5 in steps of 0.01 (the other half mirrors it), and both taken over all f;
 (2) the made-up Mercury of smooth_floor.py, every day reckoned and rounded, 3,000 rounds, by the day of the round
     in bins of six days: M, the share at 2 or less, and how much the daily step changes from one day to the next
     (its middle size, in minutes).
usage: smooth_floor_3.py OUT.json"""
import sys, json, math, random
random.seed(9); out = {'straight': {}, 'made_up_by_bin': {}}
def d4(v, j): return abs(v[j + 2] - 4 * v[j + 1] + 6 * v[j] - 4 * v[j - 1] + v[j - 2])
tot = [0, 0, 0]
for i in range(0, 51):
    f = i / 100.0; a = b = n = 0
    for rep in range(40):
        x0 = random.random(); v = [round(x0 + k * (100 + f)) for k in range(60)]
        for j in range(2, 58): d = d4(v, j); a += d <= 1; b += d <= 2; n += 1
    out['straight']['%.2f' % f] = [round(a / float(n), 3), round(b / float(n), 3)]; w = 1 if i in (0, 50) else 2; tot[0] += w * a; tot[1] += w * b; tot[2] += w * n
out['straight']['over all fractions'] = [round(tot[0] / float(tot[2]), 3), round(tot[1] / float(tot[2]), 3)]
print('(1) a straight motion rounded day by day, by the fraction of its daily step: M / share at 2 or less')
print('   ' + '; '.join('%s: %.2f / %.2f' % (k, out['straight'][k][0], out['straight'][k][1]) for k in ('0.00', '0.01', '0.02', '0.05', '0.10', '0.20', '0.25', '0.30', '0.33', '0.40', '0.50')))
print('   over all fractions: %.3f / %.3f' % tuple(out['straight']['over all fractions']))
P = 115.88
def place(t):
    L = 0.9856 * t + 2.0 * math.sin(math.radians(0.9856 * t)); a = math.radians(360.0 / P * t); return 60.0 * (L + math.degrees(math.atan2(0.375 * math.sin(a), 1 + 0.375 * math.cos(a))))
bins = [(k, min(k + 5, 112)) for k in range(3, 113, 6)]; A = {b_: [] for b_ in bins}; C = {b_: [] for b_ in bins}
for r in range(3000):
    t0 = r * P + random.random(); true = {k: place(t0 + k) for k in range(0, 116)}; v = {k: round(true[k]) for k in true}
    for k in range(3, 113): b_ = bins[(k - 3) // 6]; A[b_].append(d4(v, k)); C[b_].append(abs(true[k + 1] - 2 * true[k] + true[k - 1]))
print('(2) the made-up Mercury, every day reckoned and rounded, by the day of the round: M / share at 2 or less / the change of the daily step from day to day (middle size, minutes)')
for b_ in bins:
    x = A[b_]; n = float(len(x)); c = sorted(C[b_])[len(C[b_]) // 2]; out['made_up_by_bin']['%d to %d' % b_] = [round(sum(1 for y in x if y <= 1) / n, 3), round(sum(1 for y in x if y <= 2) / n, 3), round(c, 2)]
    print('   %3d to %3d: %.3f / %.3f / %.2f' % (b_[0], b_[1], out['made_up_by_bin']['%d to %d' % b_][0], out['made_up_by_bin']['%d to %d' % b_][1], c))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('SMOOTH FLOOR 3 DONE')
