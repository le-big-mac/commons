# edit1_l1.py : replaces the body of tally_formula in pat_l1.py by an incremental product (same counts, faster).
src = open("pat_l1.py").read()
a = src.index("    tal = {}\n    qmax = 5")
b = src.index("    return tal, npairs")
new = '''    tal = {}
    qmax = 5
    while ok(qmax + 1, 0) or ok(qmax, 0):
        qmax *= 2
    ps = primes_upto(qmax)
    npairs = 0
    prevF = {}
    s = 0
    while ok(5, s):
        prod = 1                     # product over the primes 5 <= p < q of (2 + floor(s/(p-1)))
        for q in ps:
            if not ok(q, s):
                break
            f = (1 + s // (q - 1)) * prod
            g = f - prevF.get(q, 0)
            prevF[q] = f
            prod *= 2 + s // (q - 1)
            if g:
                npairs += 1
                one = 1 if s % (q - 1) == 0 else 0
                if one:
                    key = (s + q - 1, q + 2 * s)
                    tal[key] = tal.get(key, 0) + 1
                more = g - one
                if more:
                    key = (s + q, q + 2 * s if s >= 1 else q + 1)
                    tal[key] = tal.get(key, 0) + more
        s += 1
'''
src = src[:a] + new + src[b:]
src = src.replace("ok must be 'downward closed in s' for each q (if (q, s) is ok then (q, s-1) is).", "ok must be downward closed: if (q, s) is ok then (q, s-1) and (q', s) for every q' < q are.")
open("pat_l1.py", "w").write(src)
print("done")
