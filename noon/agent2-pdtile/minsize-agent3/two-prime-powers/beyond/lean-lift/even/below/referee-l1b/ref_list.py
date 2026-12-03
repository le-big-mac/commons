# Plain listing of every pattern prime to 3 with kappa <= T (argument 1), from the definitions:
# (1) by recursion in plain Python with each pattern written out, for kappa <= TPY (argument 2);
# (2) with numpy arrays (one array element for each pattern) for kappa <= T.
# Writes the tally (kappa+, need) -> number and the numbers by kappa to list-T.json.
import sys, time, json
import numpy as np
from refcore import primes_from5, values

T = int(sys.argv[1])
TPY = int(sys.argv[2])
t0 = time.time()


def list_py(T):
    """Every pattern with kappa <= T: kappa <= T iff every (j_p - 1)(p - 1) <= T - (q - 1)."""
    tal = {}
    bykappa = {}
    n = 0
    ps = primes_from5(T + 1)
    for qi, q in enumerate(ps):
        lim = T - (q - 1)
        if lim < 0:
            break
        smaller = ps[:qi]
        jq = 1
        while (jq - 1) * (q - 1) <= lim:
            # all choices for the smaller primes: absent (0) or a rank j >= 1 with (j-1)(p-1) <= lim
            stack = [(0, [(q, jq)])]
            while stack:
                i, pat = stack.pop()
                if i == len(smaller):
                    s, kap, kplus, need = values(pat)
                    assert kap <= T
                    tal[(kplus, need)] = tal.get((kplus, need), 0) + 1
                    bykappa[kap] = bykappa.get(kap, 0) + 1
                    n += 1
                    continue
                p = smaller[i]
                stack.append((i + 1, pat))
                j = 1
                while (j - 1) * (p - 1) <= lim:
                    stack.append((i + 1, pat + [(p, j)]))
                    j += 1
            jq += 1
    return n, tal, bykappa


def list_np(T):
    tal = {}
    bykappa = {}
    n = 0
    biggest = 0
    ps = primes_from5(T + 1)
    for qi, q in enumerate(ps):
        lim = T - (q - 1)
        if lim < 0:
            break
        # arr: one element for each choice (absent or a rank) of the primes below q; the value is the
        # largest (j-1)(p-1) among them (0 for the empty choice, which stays element 0)
        arr = np.zeros(1, dtype=np.int16)
        for p in ps[:qi]:
            parts = [arr]
            j = 1
            while (j - 1) * (p - 1) <= lim:
                parts.append(np.maximum(arr, np.int16((j - 1) * (p - 1))))
                j += 1
            arr = np.concatenate(parts)
            del parts
        biggest = max(biggest, arr.size)
        jq = 1
        while (jq - 1) * (q - 1) <= lim:
            v = (jq - 1) * (q - 1)
            sarr = np.maximum(arr, np.int16(v)) if v > 0 else arr
            # element 0: the pattern q^jq alone
            s = int(sarr[0]); assert s == v
            kap = s + q - 1; kplus = kap; need = q + 2 * s
            tal[(kplus, need)] = tal.get((kplus, need), 0) + 1
            bykappa[kap] = bykappa.get(kap, 0) + 1
            n += 1
            # the others: two or more primes
            if sarr.size > 1:
                bc = np.zeros(lim + 1, dtype=np.int64)
                for a in range(1, sarr.size, 4000000):      # in blocks, to keep the memory small
                    bc += np.bincount(sarr[a:a + 4000000], minlength=lim + 1)
                for s in range(lim + 1):
                    c = int(bc[s])
                    if c:
                        kap = s + q - 1; kplus = kap + 1
                        need = q + 2 * s if s >= 1 else q + 1
                        tal[(kplus, need)] = tal.get((kplus, need), 0) + c
                        bykappa[kap] = bykappa.get(kap, 0) + c
                        n += c
            jq += 1
    return n, tal, bykappa, biggest


n1, tal1, byk1 = list_py(TPY)
print(f"plain Python listing, kappa <= {TPY}: {n1} patterns, {len(tal1)} keys (kappa+, need), {time.time()-t0:.1f} s")
n2, tal2, byk2, big = list_np(TPY)
print(f"numpy listing, kappa <= {TPY}: {n2} patterns, {len(tal2)} keys; equal to the plain Python one: {tal1 == tal2 and byk1 == byk2 and n1 == n2}")
assert tal1 == tal2 and byk1 == byk2 and n1 == n2
t1 = time.time()
n, tal, byk, big = list_np(T)
print(f"numpy listing, kappa <= {T}: {n} patterns, {len(tal)} keys, largest array {big}, {time.time()-t1:.1f} s")
# the small one is a part of the large one
for key, c in tal1.items():
    if key[0] <= TPY:      # kappa+ <= TPY: complete in both
        assert tal[key] == c, key
json.dump({"T": T, "n": n, "tally": {f"{k},{nd}": c for (k, nd), c in sorted(tal.items())},
           "bykappa": {str(k): c for k, c in sorted(byk.items())}}, open(f"list-{T}.json", "w"))
print(f"written list-{T}.json; all {time.time()-t0:.1f} s")
