# Referee: the structure of the multiset of Remark X (eleven pairs on Z_155925), read off the residues.
pairs = [13285, 15500, 20904, 54027, 55900, 58401, 99065, 119045, 124030, 127578, 140455]
B = sorted(x for x in pairs for _ in range(2))
def cls(A, q):
    c = {}
    for b in A:
        c.setdefault(b % q, []).append(b)
    return c
three = cls(B, 3)
for r, v in sorted(three.items()):
    print("class", r, "modulo 3:", len(v), "elements;",
          "modulo 9:", sorted(len(w) for w in cls(v, 9).values()),
          "modulo 27:", sorted(len(w) for w in cls(v, 27).values()),
          "modulo 81:", sorted(len(w) for w in cls(v, 81).values()),
          "| modulo 5:", {k: len(w) for k, w in sorted(cls(v, 5).items())},
          "| modulo 25:", sorted(len(w) for w in cls(v, 25).values()))
print("B modulo 5:", {k: len(w) for k, w in sorted(cls(B, 5).items())})
big = max(cls(B, 5).values(), key=len)
print("the class of fourteen modulo 25:", sorted(len(w) for w in cls(big, 25).values()),
      " modulo 7:", sorted(len(w) for w in cls(big, 7).values()))
print("B modulo 25:", sorted(len(w) for w in cls(B, 25).values()))
print("B modulo 7:", sorted(len(w) for w in cls(B, 7).values()))
print("B modulo 11:", sorted(len(w) for w in cls(B, 11).values()))
