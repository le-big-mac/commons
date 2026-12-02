# Referee: the first splits of eighteen elements (ways to write 18 as a sum of one, two or three parts) against the rows of T18's table.
import re
ROOT = "/home/agent3/lean/lift-check/even/"
t = open(ROOT + "round19/t18/result.final.md", encoding="utf-8").read()
parts = {(18,)} | {(a, 18 - a) for a in range(9, 18)} | {(a, b, 18 - a - b) for a in range(1, 17) for b in range(1, a + 1) if 1 <= 18 - a - b <= b}
a = t.index("| 3-split | equal sums | II other | III | N′ | row | row + 48620 |")
tab = t[a:t.index("\n\n", a)]
rows = [tuple(int(x) for x in m.group(1).split(",")) for m in re.finditer(r"^\| \(([\d,]+)\) \|", tab, re.M)]
print("ways to write 18 as a sum of at most three parts:", len(parts), "; rows of T18's table:", len(rows), "; different rows:", len(set(rows)), "; the same set:", set(rows) == parts)
own = {(6, 6, 6), (14, 2, 2), (10, 4, 4), (8, 6, 4)}
print("rows with a statement of their own:", len(own & set(rows)), "; the others:", len(set(rows) - own))
assert len(parts) == 37 and set(rows) == parts and len(rows) == 37 and len(set(rows) - own) == 33
# a multiset's first split is one of them: at most three classes modulo 3^j inside one class modulo 3^(j-1)
import refcount, random as rnd
r = rnd.Random(7); seen = set()
for n in (2835, 945, 405, 81, 35, 105, 4725, 27, 3):
    for _ in range(4000):
        k = r.choice([1, 2, 3, 5, 9, 27])
        B = [r.randrange(n) if r.random() < 0.5 else (r.randrange(max(1, n // k)) * k) % n for _ in range(18)]
        fs, j = refcount.first_split(B, n)
        assert fs in parts, (B, n, fs)
        seen.add(fs)
print("first splits of 36000 random multisets (nine moduli), each from the definition: all among the 37; different ones met:", len(seen))
print("RESULT refrows: 37 = 37 rows, 4 + 33: asserted")
