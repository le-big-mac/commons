# Reader: planted faults for the author's check: three spoiled copies of the smallest table (B4), written to work/tamper/.
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rd_tables import fillings, key
d = json.load(open('../exact/V-h4-3x3.json'))
k, a, b, w, G, F = d['h'], d['a'], d['b'], d['w'], d['G'], d['F']
num = a * b * sum(w)
cs, fl = fillings(a, b, k)
# find a filling with equality, and lower the entry of its right part by one (if right and left parts differ)
for m in fl:
    c = [cs[i] for i in range(len(cs)) if m >> i & 1]
    left = [(x, y, z) for (x, y, z) in c if x != a - 1]; right = [(x - 1, y, z) for (x, y, z) in c if x != 0]
    bottom = [(x, y, z) for (x, y, z) in c if y != b - 1]; top = [(x, y - 1, z) for (x, y, z) in c if y != 0]
    kl, kr, kb, kt = key(left, a - 1, b), key(right, a - 1, b), key(bottom, a, b - 1), key(top, a, b - 1)
    if kl != kr and num + G[kr] - G[kl] + F[kt] - F[kb] == 7 * sum(w[z - 1] for (_, _, z) in c):
        break
d1 = json.loads(json.dumps(d)); d1['G'][kr] -= 1
json.dump(d1, open('tamper/one-entry-lower.json', 'w'))
d2 = json.loads(json.dumps(d)); del d2['G'][kr]
json.dump(d2, open('tamper/one-entry-missing.json', 'w'))
d3 = json.loads(json.dumps(d)); d3['F'] = {kk: -v for kk, v in d['F'].items()}
json.dump(d3, open('tamper/F-sign-turned.json', 'w'))
d4 = json.loads(json.dumps(d)); d4['w'] = [7, 7, 7, 7]; d4['NUM'] = 9 * 28
json.dump(d4, open('tamper/heavier-weights.json', 'w'))
print('spoiled entry:', kr, 'of the filling', c)
