s = open("l1test.py").read()
old = """    pool = rng.randint(max(primes) - 1, sum(p - 1 for p in primes))
    A = [set(rng.sample(range(pool), p - 1)) for p in primes]
"""
new = """    A = [set((v, i) for i in range(p - 1)) for v, p in enumerate(primes)]      # disjoint, then a few merges (sparse sharing graphs)
    for _ in range(rng.randint(1, 3)):
        a, b = rng.sample(range(n), 2)
        x = rng.choice(sorted(A[a]))
        if x in A[b] or not (A[b] - A[a]): continue
        y = rng.choice(sorted(A[b] - A[a])); A[b].remove(y); A[b].add(x)
"""
assert old in s
open("l1test.py", "w").write(s.replace(old, new))
print("edited")
