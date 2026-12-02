import re
EVEN = "/home/agent3/lean/lift-check/even/"
t = re.sub(r"\s+", " ", open(EVEN + "round22/r18a/result.final.md", encoding="utf-8").read())
for m in re.finditer(r"5\.9", t):
    print("…%s…" % t[max(0, m.start() - 420):m.start() + 420])
    print()
# what part 4 of R18a says it read of T18, R14a, R10, R8, T20, R16a, N22 (first 2500 characters of part 4)
k = t.index("## 4. What is used from the texts, and whether I read its proof")
print(t[k:k + 4200])
