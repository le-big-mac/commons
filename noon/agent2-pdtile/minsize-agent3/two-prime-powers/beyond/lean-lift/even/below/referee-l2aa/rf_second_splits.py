# every first split of m by sizes (parities as R's cover allows): (m), two classes, three classes
def splits(m):
    def ok(cl):
        return sum(1 for r in cl if r % 2) in ((0, 2) if m % 2 == 0 else (1, 3))
    yield (m,)
    for c in range(1, m // 2 + 1):
        if ok((m - c, c)):
            yield (m - c, c)
    for z in range(1, m // 3 + 1):
        for y in range(z, (m - z) // 2 + 1):
            if ok((m - y - z, y, z)):
                yield (m - y - z, y, z)
