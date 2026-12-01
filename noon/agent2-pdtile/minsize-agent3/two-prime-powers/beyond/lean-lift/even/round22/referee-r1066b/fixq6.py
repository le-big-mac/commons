s = open('q6test.py').read()
old = """    dup = np.flatnonzero(Ks[1:] == Ks[:-1])
    found = []
    for t in dup:
        A = L[order[t]]; B = L[order[t + 1]]
        va = sum(M[x] for x in A if x >= 0) if (A >= 0).any() else np.zeros(e, dtype=np.int64)
        vb = sum(M[x] for x in B if x >= 0) if (B >= 0).any() else np.zeros(e, dtype=np.int64)
        if np.array_equal(va, vb): found.append((tuple(int(x) for x in A if x >= 0), tuple(int(x) for x in B if x >= 0)))
    return len(K), len(dup), found"""
new = """    dup = np.flatnonzero(Ks[1:] == Ks[:-1])
    found = []
    def vec(A):
        return sum(M[x] for x in A if x >= 0) if (A >= 0).any() else np.zeros(e, dtype=np.int64)
    # every run of equal hashes: ALL pairs inside the run are compared exactly (not only neighbours)
    starts = [t for t in dup if t == 0 or Ks[t - 1] != Ks[t]]
    for t in starts:
        u = t
        while u + 1 < len(Ks) and Ks[u + 1] == Ks[t]: u += 1
        members = [L[order[w]] for w in range(t, u + 1)]
        for x in range(len(members)):
            for y in range(x + 1, len(members)):
                if np.array_equal(vec(members[x]), vec(members[y])):
                    found.append((tuple(int(z) for z in members[x] if z >= 0), tuple(int(z) for z in members[y] if z >= 0)))
    return len(K), len(dup), found"""
assert s.count(old) == 1
open('q6test.py', 'w').write(s.replace(old, new))
print("q6test.py: all pairs inside a run of equal hashes are now compared")
