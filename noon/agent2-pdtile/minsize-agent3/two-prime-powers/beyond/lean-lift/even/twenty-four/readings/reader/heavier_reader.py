# the multiset for thirty-two elements with 2k more elements at one of its residues, counted exactly by cyc_count.py
import sys, json, math
import cyc_count as cc
rec = json.load(open("/home/agent3/lean/lift-check/even/twenty-four/final24.json"))
r = rec["32"]; n = r["n"]; P = r["pairs"]
x = int(sys.argv[1])
for m in [int(a) for a in sys.argv[2:]]:
    el = [b for b in P for _ in (0, 1)] + [x] * (m - 32)
    residues, mu = cc.from_elements(el, n)
    first, *_ = cc.count(n, residues, mu, verbose=False)
    tot = sum(first.values())
    print(f"HEAVIER m={m}: the thirty-two with {m - 30} elements at {x}: {tot} of 2^{m}; times sqrt(m)/2^m: {tot * math.sqrt(m) / 2 ** m:.6f}; first: {dict(sorted(first.items()))}", flush=True)
