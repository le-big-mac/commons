# Referee 1: two more mutations, for the descent and the step-down (nothing here tests the paper).
import io, contextlib
from itertools import combinations_with_replacement
import core, check


def run(cases):
    check.S.clear()
    check.FAILS.clear()
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        for n, mhi in cases:
            for m in range(0, mhi + 1):
                for e in combinations_with_replacement(range(n), m):
                    check.check_family(e, n, pivot_subsets=False)
    return {k: check.S[k] for k in sorted(check.S) if k.startswith('FAIL')}


cases = [(6, 5), (9, 5), (4, 6), (12, 4)]
orig = core.is_live


# 9. "live" only if EVERY occupied class modulo p^(i-1) is full (too strict): D* too small, descent must fail
def strict_live(e, p, i):
    L, M = p ** (i - 1), p ** i
    occ = set(ek % M for ek in e)
    occL = set(ek % L for ek in e)
    return len(e) > 0 and all(all(((r + t * L) % M) in occ for t in range(p)) for r in occL)


core.is_live = strict_live
check.is_live = strict_live
print('mutation 9 (live = every occupied class full):', run(cases))
core.is_live = orig
check.is_live = orig

# 10. D* with "some prime level live" in place of "every prime level live" (too large): flat pattern lemma must fail
origD = check.Dstar
check.Dstar = lambda e, n: [d for d in core.divisors(n) if d > 1 and any(core.is_live(e, p, v) for p, v in core.factor(d))]
print('mutation 10 (D* with "some" in place of "every"):', run(cases))
check.Dstar = origD
print('unmutated:', run(cases))
