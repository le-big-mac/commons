# reader, second look: the numbers of the planner's second map that section 45 names, recomputed
T, REC = 335920, 501954
U22 = {(6,4,4,4,4): 8206, (6,6,4,4,2): 7714, (8,4,4,4,2): 7682, (6,6,6,2,2): 7264, (8,6,4,2,2): 7234, (8,8,2,2,2): 6786, (10,4,4,2,2): 7522, (10,6,2,2,2): 7134, (12,4,2,2,2): 7242, (14,2,2,2,2): 7128}
N24 = {(6,6,4,4,4): 30928, (8,4,4,4,4): 30784, (10,4,4,4,2): 29800, (6,6,6,4,2): 29056, (8,6,4,4,2): 28936, (12,4,4,2,2): 28552, (10,6,4,2,2): 28216, (14,4,2,2,2): 27616, (8,6,6,2,2): 27256, (8,8,4,2,2): 27144, (12,6,2,2,2): 27096, (16,2,2,2,2): 26984, (10,8,2,2,2): 26696}
def minus(s, i):
    a = list(s); a[i] -= 2; return tuple(sorted(a, reverse=True))
def maybe(S, n): return (REC - T - S - n) // 4
closed = []
for s, n in N24.items():
    rows = []
    # P u P' a whole class of four
    if 4 in s: i = s.index(4); rows.append(('class of four', maybe(U22[minus(s, i)], n)))
    # both pairs inside one class of six or more
    for i in sorted(set(j for j in range(5) if s[j] >= 6), key=lambda j: s[j]): rows.append(('both in a class of %d' % s[i], maybe(U22[minus(s, i)], n)))
    # the pairs inside two classes (each of four or more): the smaller of the two numbers
    for i in range(5):
        for j in range(i + 1, 5):
            if s[i] >= 4 and s[j] >= 4: rows.append(('in classes of %d and %d' % (s[i], s[j]), maybe(min(U22[minus(s, i)], U22[minus(s, j)]), n)))
    rows.append(('a pair split or a whole class of two', maybe(5174, n)))
    least = min(r[1] for r in rows)
    print(s, n, '| class of four:', dict(rows).get('class of four'), '| least of all placements:', least, '| closes with 32872:', least >= 32872)
    if least >= 32872: closed.append(s)
print('closed by single bounds:', closed)
print('32 to spare:', T + 4 * 31850 + 7714 + (28872 + 2016), REC - (T + 4 * 31850 + 7714 + 28872 + 2016), '| 501834:', T + 4 * 31850 + 7714 + 28872 + 1920 + 8, '| (beta) with Z1:', T + 4 * 32428 + 4366 + 30928)
print('minutes: map', (0 * 60 + 49) - (0 * 60 + 30), '| board post to map', 49 - 31, '| board post to the reader\'s report', 66 - 31)
