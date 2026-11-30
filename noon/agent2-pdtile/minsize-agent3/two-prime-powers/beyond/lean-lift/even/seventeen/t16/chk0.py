import sys, subprocess
sys.argv = ['s16slots.py', '1', '0', '10', 'seed', '945', 'seed=945:183,183,184,184,237,237,332,332,406,406,620,620,700,700,908,908']
exec(open('s16slots.py').read().split("t0 = time.time()")[0])
for B, n in (([183, 183, 184, 184, 237, 237, 332, 332, 406, 406, 620, 620, 700, 700, 908, 908], 945), ([1, 1, 25, 25, 48, 48, 49, 49, 62, 62, 80, 80, 98, 98, 102, 102], 135), ([7, 30, 102, 102, 115, 166, 316, 316, 444, 444, 516, 652, 818, 818, 818, 818], 945)):
    cl = Counter(B); xs = list(cl); mults = [cl[b] for b in xs]; P = modinfo(n)[0]; C, wt = coeffs(mults)
    print(n, cnt(full(xs, mults, n), wt, P), len(C))
