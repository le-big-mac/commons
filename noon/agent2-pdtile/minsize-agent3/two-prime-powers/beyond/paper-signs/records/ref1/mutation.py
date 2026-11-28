# Referee 1: is the instrument able to see a false statement?  Each mutation changes one definition or one
# constant to something wrong; the checks must then report failures.  (Nothing here tests the paper.)
import sys, io, contextlib
from itertools import combinations_with_replacement
from math import comb
import core, check


def run(n_m_list):
    check.S.clear()
    check.FAILS.clear()
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        for n, mhi in n_m_list:
            for m in range(0, mhi + 1):
                for e in combinations_with_replacement(range(n), m):
                    check.check_family(e, n)
    kinds = sorted(k for k in check.S if k.startswith('FAIL'))
    return {k: check.S[k] for k in kinds}


cases = [(6, 5), (9, 5), (4, 6), (3, 8)]
print('unmutated:', run(cases))

# 1. "live" if some class modulo p^(i-1) has at least p-1 occupied subclasses (wrong)
orig = core.is_live


def wrong_live(e, p, i):
    L, M = p ** (i - 1), p ** i
    occ = set(ek % M for ek in e)
    return any(sum(((r + t * L) % M) in occ for t in range(p)) >= p - 1 for r in range(L))


core.is_live = wrong_live
check.is_live = wrong_live
print('mutation 1 (live = p-1 subclasses occupied):', run(cases))
core.is_live = orig
check.is_live = orig

# 2. the middle binomial coefficient one too small for s >= 2
orig_half = check.half
check.half = lambda s: comb(s, s // 2) - (1 if s >= 2 else 0)
print('mutation 2 (C(s, s/2) - 1 for s >= 2):', run(cases))
check.half = orig_half

# 3. mu with p in place of p - 1
orig_mu = check.mu
check.mu = lambda t: 0 if t == 1 else max(p * v for p, v in core.factor(t))
print('mutation 3 (mu with p in place of p-1):', run(cases))
check.mu = orig_mu

# 4. pivot sets without (P2)
orig_piv = check.is_pivot
check.is_pivot = lambda e, p, i, J: len(set(e[k] % p ** i for k in J)) == len(J)
print('mutation 4 (pivot sets with (P1) only):', run(cases))
check.is_pivot = orig_piv

# 5. the rank counts every level 1..i (live or not)
orig_rank = check.rank
check.rank = lambda e, p, i: i
core_rank = core.rank
core.rank = lambda e, p, i: i
print('mutation 5 (rank = i):', run(cases))
check.rank = orig_rank
core.rank = core_rank

# 6. prime 3 with the bound 2/16 in place of 3/16: needs m >= 7, so use Z_3 with m up to 8 (in cases)
src = open(check.__file__).read()
assert 'b * 16 <= 3 * 2 ** m' in src
ns = {}
exec(compile(src.replace('b * 16 <= 3 * 2 ** m', 'b * 16 <= 2 * 2 ** m'), 'check_mut6', 'exec'), ns)
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    for n, mhi in cases:
        for m in range(0, mhi + 1):
            for e in combinations_with_replacement(range(n), m):
                ns['check_family'](e, n)
print('mutation 6 (prime 3 with 2/16):', {k: v for k, v in ns['S'].items() if k.startswith('FAIL')})

# 7. corollary with mu + 1 replaced by 1 on the right
assert 'b * b * m * 4 ** (mf - 1) <= (mf + 1) * 4 ** m' in src
ns = {}
exec(compile(src.replace('b * b * m * 4 ** (mf - 1) <= (mf + 1) * 4 ** m', 'b * b * m * 4 ** (mf - 1) <= 1 * 4 ** m'),
             'check_mut7', 'exec'), ns)
with contextlib.redirect_stdout(buf):
    for n, mhi in cases:
        for m in range(0, mhi + 1):
            for e in combinations_with_replacement(range(n), m):
                ns['check_family'](e, n)
print('mutation 7 (corollary without the factor mu+1):', {k: v for k, v in ns['S'].items() if k.startswith('FAIL')})

# 8. flatness compared across classes that are NOT subclasses of one class (c and c+1): must fail
assert 'sig[c] == sig[c + t * L]' in src
ns = {}
exec(compile(src.replace('sig[c] == sig[c + t * L]', 'sig[c] == sig[(c + t * L + 1) % M]'), 'check_mut8', 'exec'), ns)
with contextlib.redirect_stdout(buf):
    for n, mhi in cases:
        for m in range(0, mhi + 1):
            for e in combinations_with_replacement(range(n), m):
                ns['check_family'](e, n)
print('mutation 8 (flatness across the wrong classes):', {k: v for k, v in ns['S'].items() if k.startswith('FAIL')})
