# Every multiset that a search of mine visited with 836930 or more (the lines "TIE" of the outputs named on the command
# line; the modulus is read from the first line of each output): counted again exactly and held against the box of
# section 41 (first split (18,2,2); one full group (6,4,4,4,4) at a level of 5; the two classes of two fill one class of four).
import sys, re, time
from badlib import bad_set, factor
t0 = time.time()
LIMIT = int(sys.argv[1])
seen = {}
for fn in sys.argv[2:]:
    txt = open(fn).read()
    n = int(re.match(r"modulus (\d+)", txt).group(1))
    for line in txt.split("\n"):
        if line.strip().startswith("TIE"):
            lst = tuple(int(x) for x in re.search(r"\[([0-9, ]+)\]\s*$", line).group(1).split(","))
            seen.setdefault((n, lst), fn)
print("distinct multisets with 836930 or more in the outputs:", len(seen))

def box(B, n):
    a3 = dict(factor(n)).get(3, 0)
    sp = None
    for j in range(1, a3 + 1):
        cl = {}
        for i, b in enumerate(B):
            cl.setdefault(b % 3 ** j, []).append(i)
        if len(cl) > 1:
            sp = sorted(cl.values(), key=len, reverse=True)
            break
    if sp is None or tuple(len(c) for c in sp) != (18, 2, 2):
        return "first split " + str(None if sp is None else tuple(len(c) for c in sp)), False
    pp = set(sp[1]) | set(sp[2])
    a5 = dict(factor(n)).get(5, 0)
    for i in range(1, a5 + 1):
        cl = {}
        for k, b in enumerate(B):
            cl.setdefault(b % 5 ** i, []).append(k)
        if len(cl) > 1:
            sizes = sorted((len(v) for v in cl.values()), reverse=True)
            fills = any(set(v) == pp for v in cl.values())
            return "(18,2,2); at 5, level %d: %s; the two classes of two fill one class: %s" % (i, sizes, fills), sizes == [6, 4, 4, 4, 4] and fills
    return "(18,2,2); never parts at 5", False

nbox = 0; nexact = 0; kinds = {}
for t, ((n, lst), fn) in enumerate(sorted(seen.items())):
    B = list(lst)
    desc, ok = box(B, n)
    nbox += ok
    kinds[(desc, len(set(B)))] = kinds.get((desc, len(set(B))), 0) + 1
    if t < LIMIT:
        c = int(bad_set(B, n)[0].sum())
        nexact += 1
        if c != 836930 or not ok:
            print("  LOOK:", n, c, desc, B, flush=True)
    elif not ok:
        print("  NOT AS THE BOX (not recounted exactly):", n, desc, B, flush=True)
print("as the box says:", nbox, "of", len(seen), "; counted again exactly:", nexact, " (%.0f s)" % (time.time() - t0))
for (desc, nv), c in sorted(kinds.items(), key=lambda kv: -kv[1]):
    print("  %4d multisets: %s; %d different values" % (c, desc, nv))
