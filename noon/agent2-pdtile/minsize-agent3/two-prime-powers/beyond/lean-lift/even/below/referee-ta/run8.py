# Referee ta, run 8: which rows of 25..38 take b(23) (T24: "beta(23) by T23, which enters no row"), and T24's os(15..21).
import sys
sys.path.insert(0, '/home/agent3/lean/lift-check/even/below/referee-ta')
import rtab
from rtab import *

Uv = {m: U_of(m)[0] for m in range(25, 42, 2)}
EV = list(range(26, 39, 2))
OD = list(range(25, 38, 2))
S0, R0 = rtab.run('smaller', {}, 38, Uvals=Uv, keep=True)
# rows taking b(23), os(23), size by size: form each row alone with a fresh 'taken'
tot = 0
first = []
for m in range(25, 39):
    f = even_row if m % 2 == 0 else odd_row
    rows = []
    for sp in parts(m):
        S0.taken = set()
        S0.limit = None
        f(S0, sp, {})
        if ('b', 23) in S0.taken:
            rows.append(sp)
    tot += len(rows)
    print(m, 'rows taking b(23):', len(rows), rows)
print('rows of 25..38 taking b(23):', tot)
# T24's os(15), ..., os(21): taken by any row? (in the reading "the smaller for each size" they are replaced)
b, NP, NUo, os_ = read_t24_given()
print("T24's os against the stored:", [(r, os_[r], S0.os[r]) for r in range(3, 22, 2)])
# b(23) raised alone
X0 = [R0[m]['X'] for m in EV]; b0 = [R0[r]['b'] for r in OD]; o0 = [R0[r]['os'] for r in OD]
def st(v):
    S, R = rtab.run('smaller', {}, 38, Uvals=Uv, over={('b', 23): v})
    return ([R[m]['X'] for m in EV] == X0, [R[r]['b'] for r in OD] == b0, [R[r]['os'] for r in OD] == o0, all(closes(R[m]['X'], m) for m in EV))
for idx, name in ((0, 'no X(m) changes'), (2, 'no os(r) changes'), (3, 'all seven close')):
    lo, hi = b[23], 2 ** 23
    assert st(lo)[idx]
    if st(hi)[idx]:
        print('b(23) raised alone:', name, 'up to 2^23 (every signing bad)')
        continue
    while hi - lo > 2:
        mid = (lo + hi) // 4 * 2
        if st(mid)[idx]:
            lo = mid
        else:
            hi = mid
    print('b(23) raised alone:', name, 'up to', lo)
print('with the largest row of the rule, 953916, for b(23):', st(953916))
