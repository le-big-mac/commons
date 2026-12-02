# Cuts out of result.md what the coordinator's message after the reports asks for the final message.
t = open("result.md", encoding="utf-8").read().split("\n")
def idx(prefix, start=0):
    return next(i for i, l in enumerate(t) if i >= start and l.startswith(prefix))
i0, i1, i3, i4, i5, i7 = idx("## 0."), idx("## 1."), idx("## 3."), idx("## 4."), idx("## 5."), idx("## 7.")
out = ["# Role J22, after the two referees' reports", "", "## The new first sentence", "", t[2], ""]
out += t[i0:i1]
out += ["## The head of the theorem as it now stands", "", next(l for l in t if l.startswith("**Theorem J22.**")), ""]
a = idx("**Remarks added after the two reports.**", i3)
out += ["## Every remark added, with whose it is", ""] + t[a:i4]
b = idx("*A marked sum (referee j22b's reading", i4)
c = idx("*A second proof of the record's case.*", i4)
out += [t[b], "", t[c], ""]
out += t[i7:]
open("final-message-2.md", "w", encoding="utf-8").write("\n".join(out) + "\n")
print(len("\n".join(out).split()), "words")
