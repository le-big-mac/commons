# Reader's check of the guess on the twelve multisets themselves: least overlap (direct count over all patterns,
# from the twist18 runs) against  4 * #{(u, v) in U x V : u, v, k in three different classes modulo 3},
# U, V the two classes of four modulo 7, k an element of the class of two modulo 5.
import json, glob
res = []
for f in sorted(glob.glob("twist18-*.json")):
    res += json.load(open(f))
seen = set()
for r in res:
    if r["name"] in seen:
        continue
    seen.add(r["name"])
    B = r["B"]
    c5, c7 = {}, {}
    for b in B:
        c5.setdefault(b % 5, []).append(b)
        c7.setdefault(b % 7, []).append(b)
    two = [v for v in c5.values() if len(v) == 2]
    four = [v for v in c7.values() if len(v) == 4]
    assert len(two) == 1 and len(four) == 2, (r["name"], c5, c7)
    U, V = four
    vals = []
    for k in two[0]:
        vals.append(4 * sum(1 for u in U for v in V if len({u % 3, v % 3, k % 3}) == 3))
    print(f"{r['name']:24s} least overlap {r['least_overlap']:3d}; guess {vals}; class of two mod 5 {two[0]}; U {sorted(set(U))} (mod 3: {sorted(u % 3 for u in set(U))}), "
          f"V {sorted(set(V))} (mod 3: {sorted(v % 3 for v in set(V))}); {'AGREE' if min(vals) == r['least_overlap'] else 'DIFFER'}")
print(len(seen), "multisets")
