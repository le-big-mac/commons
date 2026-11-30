"""Reader: the multiset of the box: its type, and the least overlap of its exact bad set with a twist (own transform)."""
import numpy as np
from exactn import count
from words21 import conditions, N, M
L = 4849845
BOX = [2722720, 2858856, 2339337, 4117113, 2066064, 218505, 3403400, 3680250, 2802660, 166335, 4500435, 2545725, 3174930,
       1708245, 3061065, 2605845, 553770, 2321550, 2325750, 2589795, 3585945]
def fwht(a):
    a = a.astype(np.int64).copy(); h = 1
    while h < a.size:
        v = a.reshape(-1, 2 * h); x = v[:, :h].copy(); y = v[:, h:].copy(); v[:, :h] = x + y; v[:, h:] = x - y; h *= 2
    return a
c, s, j, h = conditions(BOX, L)
print('the ten conditions as worded: %s; j = %s, h = %s' % (' '.join('%s=%s' % kv for kv in c.items()), j, h))
print('S3 %s S5 %s S7 %s Y %s Z %s T17 %s T19 %s' % tuple(sorted(s[k]) for k in ('S3', 'S5', 'S7', 'Y', 'Z', 'T17', 'T19')))
print('type: %d of Y and %d of Z are single elements of 7' % (len(s['Y'] & s['S7']), len(s['Z'] & s['S7'])))
cnt, first, bad = count(BOX, L)
F = fwht(bad); A = fwht(F * F); assert not (A % N).any(); A //= N
assert A[0] == cnt == A[N - 1]
inner = A[1:N - 1]; m = int(inner.min()); where = np.flatnonzero(inner == m) + 1
pat = lambda k: ''.join('-' if k >> i & 1 else '+' for i in range(M))
print('exact count %d; least overlap of the exact bad set with its twist over the patterns that are not constant: %d, at %d patterns: %s; the best lift has %d'
      % (cnt, m, len(where), ' '.join(pat(int(k)) for k in where), 2 * cnt - m))
