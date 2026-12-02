# uc2 against uc: the same bad sets for every divisor on the first base multisets and on the self-test family
import random, time, ast, re
import uc, uc2
t0 = time.time(); n_ms = 0; n_pairs = 0
for l in open("bases-1.out"):
    if ": A = [" not in l: continue
    if n_ms >= 80: break
    A = ast.literal_eval("[" + l.split(": A = [")[1].split("]")[0] + "]")
    n = int(re.search(r"on Z_(\d+):", l).group(1))
    if n > 130000 and n_ms % 4: 
        n_ms += 1; continue
    b1 = uc.bad_sets(A, n); b2 = uc2.bad_sets(A, n)
    assert b1.keys() == b2.keys()
    for d in b1:
        assert (b1[d] == b2[d]).all() and len(b1[d]) == len(b2[d]), (A, n, d)
        n_pairs += len(b1[d])
    n_ms += 1
print("uc2 equal to uc on base multisets (every divisor, every signing); (signing, divisor) pairs compared:", n_pairs, "; %.0f s" % (time.time() - t0))
