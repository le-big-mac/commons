# Referee (second look): on what the "at most 16" of the first report was counted. Class of ten with first split (6,2,2) on Z_15:
# signings bad at 15 and not at 5, over the structures of residues modulo 5 whose class sizes modulo 5 fit (a) into (4,4,2,2,2)
# (what the list (6,6,4,4,4) leaves beside a class Y that is (2,2,2,2,2) modulo 5), (b) into (6,6,4,4,4) with no condition on Y.
import itertools
from refpi import bad_at
ba = (-1, None); bb = (-1, None); na = nb = cnt = 0
for a in itertools.combinations_with_replacement(range(5), 6):
    for b in itertools.combinations_with_replacement(range(5), 2):
        for c in itertools.combinations_with_replacement(range(5), 2):
            cnt += 1
            sizes = sorted([sum(1 for x in a + b + c if x == r) for r in range(5)], reverse=True)
            fa = all(s <= m for s, m in zip(sizes, (4, 4, 2, 2, 2))); fb = all(s <= m for s, m in zip(sizes, (6, 6, 4, 4, 4)))
            if not fb: continue
            X = [(6 * r) % 15 for r in a] + [(6 * r + 10) % 15 for r in b] + [(6 * r + 5) % 15 for r in c]
            t = int((bad_at(X, 15) & ~bad_at(X, 5)).sum())
            nb += 1
            if t > bb[0]: bb = (t, (a, b, c))
            if fa:
                na += 1
                if t > ba[0]: ba = (t, (a, b, c))
print(f"{cnt} structures; (a) {na} of them have at most (4,4,2,2,2) elements in the classes modulo 5: the largest number of signings bad at 15 and not at 5 among these is {ba[0]}, at {ba[1]}; (b) {nb} have at most (6,6,4,4,4): the largest among these is {bb[0]}, at {bb[1]}")
