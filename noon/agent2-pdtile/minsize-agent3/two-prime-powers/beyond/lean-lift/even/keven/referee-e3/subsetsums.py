import itertools
def distinct(ps):
    for signs in itertools.product([1, -1], repeat=len(ps)):
        sums = set()
        for mask in itertools.product([0, 1], repeat=len(ps)):
            sums.add(sum(2 * s * p for s, p, m in zip(signs, ps, mask) if m))
        if len(sums) != 2 ** len(ps): return False
    return True
print("subset sums distinct for every signing: {3,5,7,11}:", distinct([3, 5, 7, 11]), " {3,5,11,13}:", distinct([3, 5, 11, 13]), " {5,7,11}:", distinct([5, 7, 11]))
