a = open("../r10/result.as-returned.md", encoding="utf-8").read().split("\n")
b = open("../r10/result.as-at-second-look.md", encoding="utf-8").read().split("\n")
pairs = [(19, 32, "Lemma III, statement"), (21, 34, "Lemma W, head"), (22, 35, "Lemma W (1)"), (23, 36, "Lemma W (2)"), (43, 80, "proof of O10+"),
         (45, 82, "proof of Lemma III"), (47, 84, "proof of Lemma W (1)"), (48, 85, "proof of Lemma W (2)"), (71, 108, "proof of Theorem R"), (73, 110, "proof of Remark R'"),
         (15, 28, "Fact E14"), (26, 39, "Lemma H (a)"), (27, 40, "Lemma H (b)"), (28, 41, "Lemma H (c)"), (29, 42, "Lemma H, last line")]
for i, j, name in pairs:
    print("%-22s old line %d, new line %d: %s" % (name, i, j, "the same" if a[i - 1] == b[j - 1] else "DIFFERENT"))
# every line of the text as returned that no longer stands in the revised text
gone = [i + 1 for i, line in enumerate(a) if line.strip() and line not in b]
print("lines as returned that do not stand unchanged in the revised text:", gone)
