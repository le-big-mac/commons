# Cuts out of result.md what the brief asks for the final message: the first sentence, part 0, the head of the theorem,
# parts 3 and 5 whole, and the table of part 4.
t = open("result.md", encoding="utf-8").read().split("\n")
def idx(prefix):
    return next(i for i, l in enumerate(t) if l.startswith(prefix))
i0, i1, i2, i3, i4, i5, i6 = [idx("## %d." % k) for k in range(7)]
out = []
out.append("# Role J22: " + t[0][2:])
out.append("")
out.append(t[2])
out.append("")
out += t[i0:i1]
out.append("## 1. Theorem J22: its head")
out.append("")
out.append(next(l for l in t if l.startswith("**Theorem J22.**")))
out.append("")
out += t[i3:i4]
out.append("## 4. What it rests on: the table")
out.append("")
tab = [l for l in t[i4:i5] if l.startswith("| ") or l.startswith("|---")]
k = next(i for i, l in enumerate(tab) if l.startswith("| row | what the closing takes"))
tab = tab[k:]
end = next((i for i, l in enumerate(tab) if i > 1 and not l.startswith("| (") and not l.startswith("| 46") and not l.startswith("| every") and not l.startswith("|---")), len(tab))
out += tab[:end]
out.append("")
out += t[i5:i6]
out.append("The full text, with the quotations of the seven statements, the checks (a) to (h), the list of what is newer than the second looks and part 6, is `roundj/j22/result.md`; the programs and their outputs are beside it.")
open("final-message.md", "w", encoding="utf-8").write("\n".join(out) + "\n")
print(len("\n".join(out).split()), "words;", len(tab[:end]), "table lines")
