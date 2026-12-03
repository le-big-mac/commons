# my own edit of my own program: the families at eighteen elements as at sixteen; more digits
s = open("refcount.py", encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a, s.count(a))
    s = s.replace(a, b)
rep("                    if m <= 16 or n in (15, 21):\n                        yield", "                    if True:\n                        yield")
rep("for _ in range(14 if m <= 16 else 4):", "for _ in range(14):")
rep("        if m <= 16:\n            yield (\"joint 5,7 on Z_105\"", "        if True:\n            yield (\"joint 5,7 on Z_105\"")
rep("k = (10 if m <= 14 else 6 if m == 16 else 2) if mod == 385 else (10 if m <= 16 else 4)", "k = (10 if m <= 14 else 6) if mod == 385 else 10")
rep("if len(seen) >= (6 if mod != 385 else (4 if m <= 16 else 2)):", "if len(seen) >= (6 if mod != 385 else 4):")
rep("                if m == 18 and n > 105:\n                    continue\n", "")
rep("for _ in range(4 if m <= 16 else 1):", "for _ in range(4):")
rep("for _ in range(3 if m <= 14 else (2 if m == 16 else 0)):", "for _ in range(3 if m <= 14 else 2):")
rep('print("  %-34s %-4s %.6f   at %s"', 'print("  %-34s %-4s %.10f   at %s"')
open("refcount.py", "w", encoding="utf-8").write(s)
print("edited")
