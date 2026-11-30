# the largest value of |O_C||O_K| + |O_K| M_C + |O_C| M_K over the pairs of T16's Lemma S8 with O not empty
# ((6,1,1): the two ends of |O| + M <= 8 and every point between)
L = {"(6,2)": [(4, 40)], "(5,3)": [(8, 6)], "(4,3,1)": [(6, 0)], "(4,2,2)": [(8, 24)], "(3,3,2)": [(6, 4)], "(6,1,1)": [(o, 8 - o) for o in range(0, 9)]}
best = []
for a in L:
    for b in L:
        v = max(oc * ok + ok * mc + oc * mk for oc, mc in L[a] for ok, mk in L[b])
        best.append((v, a, b))
best.sort(reverse=True)
print(best[:6])
