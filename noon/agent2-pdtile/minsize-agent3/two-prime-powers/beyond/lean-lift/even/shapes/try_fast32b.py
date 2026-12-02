import json, sys, os, time, collections
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'twenty-four'))
from fastmulti2 import Counter
from exactmulti import count_multi
F42 = json.load(open('../twenty-four/final24.json')); m = sys.argv[1]; N = int(sys.argv[2]); e = F42[m]
B = sorted(b % N for b in e['pairs'] for _ in range(2)); q = N // 25; idem = q * pow(q, -1, 25) % N
for k in range(8):                                   # eight pairs taken apart: one element of each gets another second digit of 5
    B[2 * k] = (B[2 * k] + 5 * (k % 4 + 1) * idem) % N
print(m, 'elements,', len(set(B)), 'different values on Z_%d' % N, flush=True)
C = Counter(N); t = time.time(); c = C.count(B); print('fast', c, '%.2f s' % (time.time() - t), flush=True)
