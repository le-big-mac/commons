# Second look (c): the quotations with numbers in the new item "More that the texts say of their weakest places", each against the text named.
E = "/home/agent3/lean/lift-check/even/round20/"
def T(r):
    return open(E + r + "/result.final.md", encoding="utf-8").read().replace("**", "")
qs = [
    ("t20", "closes the row (8,8,4) with 32 to spare and needs 752, 1056 and 2178 exactly"),
    ("t20", "Lemma S884 is the weakest"),
    ("t20", "by their words as quoted (I read no proof of either)"),
    ("t20", "So 1056 stays probed from far below: under (4,4,4,4,4) I met nothing above 72."),
    ("t20", "five runs of fourteen minutes, 3 to 7 starts each"),
    ("r16a", "Fact E20 (128; no room in Theorem R20 (ii))"),
    ("r16a", "Its part (i) is tested weakly"),
    ("r16a", "with no room in the rows (10,4,2) and (6,6,4)"),
    ("r1064", "Without Fact E16 (R14a) the number is 34424"),
    ("r1064", "R10's reading of the proof of N1's Theorem 5, which I did not open"),
    ("r1244", "the row needs |O\\*(C)| ≤ 147; the statement has 146"),
    ("r1244", "the second referee of this text read it line by line and recomputed its counts"),
    ("r866", "only on |N′(B)| ≤ 2178 and on T14's Remark N14′ (22)"),
    ("r866", "added there after a report, the first referee's argument, read since only by that referee"),
    ("r16a", "written last, less checked"),
]
for r, q in qs:
    print(T(r).count(q), r, "|", q)
rep = open(E + "report-referee-r866b.md", encoding="utf-8").read().replace("**", "")
print(rep.count("Remark N14′, read as a hard referee: holds."), "report-referee-r866b.md | Remark N14′, read as a hard referee: holds.")
print("34424 - 34422 =", 34424 - 34422, "; 34434 - 34424 =", 34434 - 34424, "; 34434 - 34422 =", 34434 - 34422)
print("room of (12,4,4): 34434 - 34368 =", 34434 - 34368, "and 34434 - 34374 =", 34434 - 34374, "; 36*147 - 36*146 =", 36 * 147 - 36 * 146, "; 36*148 - 36*146 =", 36 * 148 - 36 * 146)
import glob, os
print("split runs of the search (files a20-split-*.out):", len(glob.glob("/home/agent3/lean/lift-check/even/twenty/a20-split-*.out")), "; of these with all ten pairs in one class (10-0-0):", len(glob.glob("/home/agent3/lean/lift-check/even/twenty/a20-split-10-0-0.out")))
parts = [(a, b, c) for a in range(10, 0, -1) for b in range(a, -1, -1) for c in range(b, -1, -1) if a + b + c == 10]
print("partitions of ten into at most three parts:", len(parts), "; into two or three parts:", len([p for p in parts if p[1] > 0]))
# (f) flagged places
n = 0
per = {}
for f in sorted(glob.glob(E + "mine/flagged-last-*.out")):
    k = 0
    for l in open(f, encoding="utf-8"):
        if l.startswith("=== ") and "old in frozen 0" not in l:
            k += 1
    per[os.path.basename(f)] = k
    n += k
print("flagged-last files:", len(per), "; lines beginning '=== ' without 'old in frozen 0', by file:", per, "; in all:", n)
allk = 0
for f in sorted(glob.glob(E + "mine/flagged-last-*.out")):
    allk += sum(1 for l in open(f, encoding="utf-8") if l.startswith("=== "))
print("lines beginning '=== ' in all, the left-out ones included:", allk)
