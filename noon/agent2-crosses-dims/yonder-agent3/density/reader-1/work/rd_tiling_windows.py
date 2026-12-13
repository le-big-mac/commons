# Reader: (*) on the seven windows of the tiling, for each table, with my own key routine.
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rd_tables import key
for name in ['W-h3-4x4', 'W-h4-3x4', 'W-h5-3x3', 'V-h3-4x4', 'V-h4-3x3', 'V-h5-3x3', 'H-h4-3x4', 'H-h5-3x3']:
    d = json.load(open('../exact/' + name + '.json'))
    k, a, b, w, G, F = d['h'], d['a'], d['b'], d['w'], d['G'], d['F']
    num = a * b * sum(w)
    slacks = []
    wins = set()
    for i in range(7):
        for j in range(7):
            c = [(x, y, z) for x in range(a) for y in range(b) for z in range(1, k + 1) if ((x + i) + 2 * (y + j) + 3 * z) % 7 == 0]
            kk = key(c, a, b)
            if kk in wins: continue
            wins.add(kk)
            val = sum(w[z - 1] for (x, y, z) in c)
            left = [(x, y, z) for (x, y, z) in c if x != a - 1]; right = [(x - 1, y, z) for (x, y, z) in c if x != 0]
            bottom = [(x, y, z) for (x, y, z) in c if y != b - 1]; top = [(x, y - 1, z) for (x, y, z) in c if y != 0]
            slacks.append(num + G[key(right, a - 1, b)] - G[key(left, a - 1, b)] + F[key(top, a, b - 1)] - F[key(bottom, a, b - 1)] - 7 * val)
    print(name, 'different windows of the tiling:', len(wins), 'slack in (*):', slacks)
