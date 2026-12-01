# The same exact program, but WITHOUT the pairs shortcut: every element is its own coordinate (mu = 1),
# so the count runs over all 2^m signings.
import sys, json
import cyc_count as cc
rec = json.load(open("/home/agent3/lean/lift-check/even/twenty-four/final24.json"))
key = sys.argv[1]
r = rec[key]; n = r["n"]
elems = []
for b in r["pairs"]:
    elems += [b, b]
mu = [1] * len(elems)
first, ranks, least, divs, strides = cc.count(n, elems, mu, verbose=False)
total = sum(first.values())
theirs = {int(k): v for k, v in r["first"].items()}
print(f"ALLSIGNINGS m={r['m']} signings {2 ** len(elems)} total={total} total_equal={total == r['count']} first_equal={first == theirs}")
