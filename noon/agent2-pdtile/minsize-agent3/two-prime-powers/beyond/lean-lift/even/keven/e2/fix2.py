p1 = open('part1.md').read(); p2 = open('part2.md').read()
def rep(s, a, b):
    assert s.count(a) == 1, (s.count(a), a[:60]); return s.replace(a, b)
p1 = rep(p1, "# Role E2: outside shape (1b) every decoration has K_same < 1.173886, below the record 1.177368 of shape (1b). So K_even is the supremum over shape (1b) alone (28 November 2026, evening; a fresh instance)",
 "# Role E2: outside shape (1b) every decoration has K_same < 1.173886, below the record 1.177368 of shape (1b); so K_even is the supremum over shape (1b) alone. Given Theorems K and Q and K_odd; without K_odd the same except when a class modulo 3 has an odd number ≥ 7 of elements (28 November 2026, evening; a fresh instance)")
p1 = rep(p1, "I do not know the suprema of the three types; the search of section 3 found nothing above 1.0887.",
 "With the line n = 2 of the table (whose proof gives σ₀ + (K_same(D_0) − 1)/2): for a pair in the class, the supremum lies between (1 + K_even)/2 and (1 + K_even)/2 + σ₀. I do not know the suprema of the three types; the search of section 3 found nothing above 1.0887.")
p2 = rep(p2, "and by hand (not computed) 1/64 for the pattern 45 in type OO (a triple in the class 1, five single elements in one class modulo 9 inside the class 2, spread over the classes modulo 5).",
 "and 1/64 for the pattern 45 in type OO by {10, 40, 25, 20, 11, 2, 38, 29} on Z_45 (a triple in the class 1, five single elements in one class modulo 9 inside the class 2, spread over the classes modulo 5; K_same = 65/64, all of it at 45; `extra45.out`).")
p2 = rep(p2, "`extras_e2.py` (`extras_e2.out`), three one-off patch scripts", "`extras_e2.py` (`extras_e2.out`), `extra45.py` (`extra45.out`), three one-off patch scripts")
p2 = rep(p2, "`fix1.py` and the parts", "`fix1.py`, `fix2.py` (wording) and the parts")
open('part1.md', 'w').write(p1); open('part2.md', 'w').write(p2); open('result.md', 'w').write(p1 + p2); print("ok", len(p1) + len(p2))
