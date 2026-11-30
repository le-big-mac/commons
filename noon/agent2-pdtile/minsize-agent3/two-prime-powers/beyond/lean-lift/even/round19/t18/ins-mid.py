MIDLIST = [((4, 4, 4, 2, 2), (2,)), ((9, 1, 1, 1, 1), (1, 1, 1, 1, 1)), ((6, 4, 2, 2, 2), (2,)), ((8, 2, 2, 2, 2), (2,)), ((7, 3, 1, 1, 1), (1, 1, 1, 1, 1)),
           ((7, 1, 1, 1, 1), (3, 1, 1, 1, 1)), ((5, 5, 1, 1, 1), (1, 1, 1, 1, 1)), ((5, 1, 1, 1, 1), (5, 1, 1, 1, 1)), ((4, 4, 2, 2, 2), (4,)), ((4, 4, 2, 2, 2), (2, 2)),
           ((6, 2, 2, 2, 2), (4,)), ((5, 3, 3, 1, 1), (1, 1, 1, 1, 1)), ((5, 3, 1, 1, 1), (3, 1, 1, 1, 1)), ((5, 1, 1, 1, 1), (3, 3, 1, 1, 1))]
def two_group25():
    """18 residues modulo 25: two classes modulo 5 (two groups at level 2), each with the given subclass sizes"""
    ga, gb = rng.choice(MIDLIST); d0, d1 = rng.sample(range(5), 2); out = []
    for d, sizes in ((d0, ga), (d1, gb)):
        subs = rng.sample(range(5), len(sizes))
        for sub, sz in zip(subs, sizes): out += [d + 5 * sub] * sz
    assert len(out) == 18
    return out
