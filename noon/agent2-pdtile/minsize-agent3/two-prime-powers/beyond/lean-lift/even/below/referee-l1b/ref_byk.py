# Why ref_w.py printed "numbers by kappa equal: False": the formula's table has entries 0 (odd kappa, s without a pattern).
import json
from refcore import primes_from5
J = json.load(open('list-100.json'))
bykL = {int(k): c for k, c in J['bykappa'].items()}
ps = primes_from5(102)
def F(q, s):
    if s < 0: return 0
    v = 1 + s // (q - 1)
    for p in ps:
        if p >= q: break
        v *= 2 + s // (p - 1)
    return v
byk = {}
for q in ps:
    if q - 1 > 100: break
    for s in range(0, 100 - q + 2):
        byk[s + q - 1] = byk.get(s + q - 1, 0) + F(q, s) - F(q, s - 1)
zero = sorted(k for k, c in byk.items() if c == 0)
nz = {k: c for k, c in byk.items() if c}
print(f"formula's numbers by kappa (kappa <= 100): {len(byk)} entries, {len(zero)} of them 0 (all at odd kappa: {all(k % 2 for k in zero)}); without them equal to the listing's {len(bykL)} entries: {nz == bykL}; sum {sum(nz.values())}")
