# Second look, Remark A': for every structure of the first live level of 11 (twenty-one elements, U-pieces of any
# size), every P in {3,5,7} and every way to say which T-piece (or none) holds each S_p of P whole, is there a way to
# give every T-piece a sum of the parity that the definition of F_11(P; v, e) asks?  A T-piece of s elements has a
# sum of the parity of s; the definition asks v + sum of e_p p over the S_p inside it: odd if an even number of sets
# lie inside it, even if an odd number.  A piece that holds S_p whole has at least |S_p| elements (the sets may
# overlap, so no more is asked).  This is asked of ALL P, admissible or not.
import itertools
import tab
SIZE = {3: 2, 5: 4, 7: 6}
cases = 0
ok_by_k = {}
least = {}
for (k, T, U) in tab.structures(11):
    r = len(T)
    for n in range(4):
        for P in itertools.combinations((3, 5, 7), n):
            for where in itertools.product([None] + list(range(r)), repeat=n):
                cases += 1
                good = True
                for i, s in enumerate(T):
                    inside = [p for p, w in zip(P, where) if w == i]
                    if any(SIZE[p] > s for p in inside):
                        good = False
                        break
                    if (s - 1 - len(inside)) % 2:
                        good = False
                        break
                if good:
                    ok_by_k[k] = ok_by_k.get(k, 0) + 1
                    least[k] = min(least.get(k, 99), sum(T))
print("cases (structure, P, where the sets of P lie):", cases)
print("cases with every parity right, by the number k of single elements:", sorted(ok_by_k.items()))
print("the least number of elements in the T-pieces among them, by k:", sorted(least.items()), "; 3r - 1 = 32 - 3k:",
      [(k, 32 - 3 * k) for k in sorted(least)])
assert min(ok_by_k) == 6, ok_by_k
assert all(least[k] >= 32 - 3 * k for k in least)
print("no case with at most five single elements has every parity right (ASSERTED); with six single elements some have")
