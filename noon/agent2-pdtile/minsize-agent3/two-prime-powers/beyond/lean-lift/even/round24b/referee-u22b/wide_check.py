# Referee u22b, second look: recount of my copy D's examples for the WIDE readings (3 let into the divisor):
# W1: Fact T'' with e'' prime to 5 only: signings outside sum 0 bad at some 5^i e'' (e'' > 1, 5 not dividing e'') and
#     not at 5^i, under a list where Fact T'' (e'' prime to 15) has none;
# and the same count with e'' prime to 15 (the text's words), which must be 0 under the lists with a class of ten.
import re, sys
import uc2 as uc
import fam2 as F
for l in open("forkD/mod3-3.out"):
    if not l.startswith("W1 example"): continue
    m = re.search(r"A = \[([^\]]*)\] on Z_(\d+)", l)
    A = [int(t) for t in m.group(1).split(",")]; n = int(m.group(2))
    i, lst = uc.list_at_5(A, n)
    bs = uc.bad_sets(A, n, only_prime_to_3=False)
    pure = set(bs[5 ** i].tolist())
    wide = set(); narrow = set()
    for d, arr in bs.items():
        if F.v5(d) == i and d != 5 ** i:
            for x in arr.tolist():
                if x not in pure:
                    wide.add(x)
                    if d % 3: narrow.add(x)
    print("list %s at level %d on Z_%d: signings outside sum 0 bad at some 5^i e'' and not at 5^i: with 3 let into e'': %d ; with e'' prime to 15 (the text's words): %d" % (lst, i, n, 2 * len(wide), 2 * len(narrow)))
