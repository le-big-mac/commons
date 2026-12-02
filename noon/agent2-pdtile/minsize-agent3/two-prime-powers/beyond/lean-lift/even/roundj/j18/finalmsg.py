# Cuts out of result.md what the brief asks for the final message (role J18): the first sentence, part 0,
# the head of the theorem, parts 3 and 5 whole, and the table of part 4.
L = open("result.md", encoding="utf-8").read().split("\n")
def idx(start): return next(i for i, l in enumerate(L) if l.startswith(start))
i0, i1, i2, i3, i4, i5, i6 = (idx(h) for h in ("## 0. In short", "## 1. Theorem J18", "## 2. The checks", "## 3. The footing", "## 4. What it rests on", "## 5. The box against", "## 6. Whose is what"))
out = [L[0], "", L[2], ""] + L[i0:i1] + [L[i1], "", L[i1 + 2], ""] + L[i3:i4]
t0 = next(i for i in range(i4, i5) if L[i].startswith("| row | what the closing takes"))
t1 = next(i for i in range(t0, i5) if not L[i].startswith("|"))
out += ["## 4. What it rests on: the table", ""] + L[i4 + 2:i4 + 3] + [""] + L[t0:t1] + ["", L[t1 + 1], ""] + L[i5:i6]
open("final-message.md", "w", encoding="utf-8").write("\n".join(out) + "\n")
print("RESULT finalmsg: final-message.md written,", len(" ".join(out).split()), "words")
