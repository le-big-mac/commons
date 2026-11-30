# copy A: is the box's multiset (section 36) an image x -> a*x + c of the brief's multiset on Z_2835?
from math import gcd
n = 2835
box = [7, 697, 1060, 1504, 1540, 1878, 1954, 2101, 2228, 2371]
brief = [36, 59, 60, 94, 357, 993, 1836, 1965, 2232, 2598]
target = set(box)
hits = []
for a in range(1, n):
    if gcd(a, n) != 1:
        continue
    img = [(a * x) % n for x in brief]
    for t in box:
        c = (t - img[0]) % n
        if set((y + c) % n for y in img) == target:
            hits.append((a, c))
print("maps x -> a*x + c of Z_2835 taking the brief's ten pairs onto the box's ten pairs:", len(hits), hits[:5])
