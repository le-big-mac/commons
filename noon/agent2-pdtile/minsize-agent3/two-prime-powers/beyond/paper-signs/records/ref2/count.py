# distinct exhaustive (n, m) blocks over all output files, counted from the "all N multisets done" lines
import re, glob
blocks = {}
for f in sorted(glob.glob("/home/agent3/paper2/ref2/brute-*.out")):
    for line in open(f):
        m = re.match(r"n=(\d+) m=(\d+): all (\d+) multisets done", line)
        if m:
            n, mm, N = map(int, m.groups())
            assert blocks.get((n, mm), N) == N
            blocks[(n, mm)] = N
tot = sum(blocks.values())
sign = sum(N * 2 ** mm for (n, mm), N in blocks.items())
byn = {}
for (n, mm), N in blocks.items():
    byn.setdefault(n, [0, 0])
    byn[n][0] += N
    byn[n][1] = max(byn[n][1], mm)
print("complete blocks (n: multisets, largest m):", {n: tuple(v) for n, v in sorted(byn.items())})
print("distinct multisets in complete blocks:", tot, " signings:", sign)
kinds = {"m=0": 0, "odd m": 0, "even m<=12": 0, "even m>=14": 0}
for (n, mm), N in blocks.items():
    k = "m=0" if mm == 0 else "odd m" if mm % 2 else "even m<=12" if mm <= 12 else "even m>=14"
    kinds[k] += N
print("by kind of m:", kinds)
print("m >= 7 cases:", sum(N for (n, mm), N in blocks.items() if mm >= 7))
