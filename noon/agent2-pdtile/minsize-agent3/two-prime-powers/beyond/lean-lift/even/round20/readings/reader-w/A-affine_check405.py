# copy A: are the two multisets with 219190 images of each other modulo 405 (the part prime to 7)?
from math import gcd
from collections import Counter
n = 405
box = [7, 697, 1060, 1504, 1540, 1878, 1954, 2101, 2228, 2371]
brief = [36, 59, 60, 94, 357, 993, 1836, 1965, 2232, 2598]
tb = Counter(x % n for x in box)
hits = []
for a in range(1, n):
    if gcd(a, n) != 1:
        continue
    img = [(a * x) % n for x in brief]
    for c in range(n):
        if Counter((y + c) % n for y in img) == tb:
            hits.append((a, c))
print("box mod 405:", sorted(x % n for x in box))
print("brief mod 405:", sorted(x % n for x in brief))
print("maps x -> a*x + c of Z_405 taking the brief's pairs mod 405 onto the box's pairs mod 405:", len(hits), hits[:5])
