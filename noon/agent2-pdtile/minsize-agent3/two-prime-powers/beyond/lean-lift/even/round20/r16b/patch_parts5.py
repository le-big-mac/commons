"""one-off edit of part3b.md: the entries of the clause table after the last round (numbers copied from part3lines.md)."""
def edit(p, pairs):
    s = open(p, encoding='utf-8').read()
    for old, new in pairs:
        assert s.count(old) == 1, (p, s.count(old), old[:70]); s = s.replace(old, new)
    open(p, 'w', encoding='utf-8').write(s)
edit('part3b.md', [
("""(12,2,2), (10,4,2), (8,4,4), (8,6,2): NOT met (the list and the table have the largest); the other 25 rows: not built |""", """(12,2,2), (10,4,2), (8,4,4), (8,6,2): NOT met (the largest X_W are 2192 of 2202, 2152 of 2208, 2144 of 2168, 2064 of 2168: the table); the other 25 rows: not built |"""),
("""| NOT met: 4 is the largest |""", """| NOT met: 8 is the largest (the table, case "other") |"""),
("""| MET (512 and 32: the records); with E_x(A) ≠ ∅ (the built family "k11A"): the list |""", """| MET (512 and 32: the records); with E_x(A) ≠ ∅ (the built family "k11A", 404 multisets): at most 6 outside Q5, \\|S\\| at most 518 |"""),
("""| MET (544 + 0); with Y ≠ ∅ the largest is in the list |""", """| MET (544 + 0); the largest with C meeting all five classes is 48 (the list, "b1: S + 4Y") |"""),
("""| MET (34434); nothing above |""", """| MET (34434: the three records in `named20.py`, and the first exploration; the largest in the runs of `test20.py` is 34402); nothing above |"""),
("""| not met: the list has the largest |""", """| not met: 2048 is the largest; the largest S + 4Y + N′(B) there is 2560, where 2722 is needed |"""),
("""| the arithmetic of the tables | `rows16.py`, `tables20.py` | asserted |""", """| the counts for seven, nine and eleven elements at powers of 7 (n(6), n(8), ω(9), n(10) of Lemma E20) | `test_n10.py`: every multiset of Z_7, random ones of Z_49 and Z_343 | MET (2, 6, 20, on Z_7) |
| the arithmetic of the tables | `rows16.py`, `tables20.py` | asserted |"""),
])
print('part3b edited')
