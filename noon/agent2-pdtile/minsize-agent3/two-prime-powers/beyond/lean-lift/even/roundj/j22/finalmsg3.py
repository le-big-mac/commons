# Cuts out of result.md what the coordinator's last message asks for the final message (its point (4)).
t = open("result.md", encoding="utf-8").read().split("\n")
def idx(prefix, start=0):
    return next(i for i, l in enumerate(t) if i >= start and l.startswith(prefix))
i0, i1, i3, i4, i5, i6, i7 = [idx("## %d." % k) for k in (0, 1, 3, 4, 5, 6, 7)]
out = ["## The new first sentence", "", t[2], ""]
out += t[i0:i1]
out += ["## The head of Theorem J22, with its \"Given\" whole", "", next(l for l in t if l.startswith("**Theorem J22.**")), ""]
out += ["## The remarks and lines of (2), whole as they now stand", ""]
a = idx("**For which texts", i3); b = idx("**Do the row texts take a value", i3)
out += t[a:b]
out += [t[idx("- *Remark F5 (referee j22b's).*", i3)], "", t[idx("- *Remark F6 (referee j22b's).*", i3)], ""]
c = idx("*A marked sum (referee j22b's reading", i4); d = idx("*After the reports, for (14,4,4)", i4)
e = idx("*A second text that states the record's case", i4)
out += t[c:e] + t[e:idx("*The texts' words for (14,4,4):*", i4)]
f = idx("### The last replacements, after the two second looks", i7)
out += ["## One line for each change, the numbers, the sentences outside the changes, what I could not do", ""] + t[f + 1:]
open("final-message-3.md", "w", encoding="utf-8").write("\n".join(out) + "\n")
print(len("\n".join(out).split()), "words")
