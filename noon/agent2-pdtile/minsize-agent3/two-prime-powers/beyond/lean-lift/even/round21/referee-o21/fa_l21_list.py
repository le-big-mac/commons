# Copy A of the referee: Lemma L21, step (2): all ways for twenty-one elements to have, at one level of 7, a full
# group (seven classes) and other classes, every occupied class of at least two elements and some class of at least seven.
from fa_lib import parts, allparts
found = []
for g in range(7, 22):
    for G in parts(g, 7):
        if min(G) < 2:
            continue
        for p in allparts(21 - g):
            if p and min(p) < 2:
                continue
            if max(G + p) >= 7:
                found.append((G, p))
for G, p in found:
    print("full group", G, "other classes", p)
print("structures:", len(found))
# with fewer than twenty-one elements (the text's remark on T19 and T20): the same list for 19 and 20
for m in (18, 19, 20):
    c = []
    for g in range(7, m + 1):
        for G in parts(g, 7):
            if min(G) < 2:
                continue
            for p in allparts(m - g):
                if p and min(p) < 2:
                    continue
                if max(G + p) >= 7:
                    c.append((G, p))
    print(m, "elements:", c)
