"""Checks of the text after the changes: every Old wording of the last section occurs exactly once in the text as returned,
every New wording occurs in the present text before the last section; the numbers of the statements stand in both texts;
every quotation of the report in the new head paragraph and in the new part of section 3 occurs in the report."""
import re
a = open('result.as-returned.md', encoding='utf-8').read(); b = open('result.md', encoding='utf-8').read()
rep = open('../report-referee-p2.md', encoding='utf-8').read()
i = b.index("## 8. Changes after the referee's report"); body, last = b[:i], b[i:]
olds = re.findall(r"^    - Old: (.*)$", last, flags=re.M); news = re.findall(r"^    - New: (.*)$", last, flags=re.M)
bad = 0
for o in olds:
    if a.count(o.replace(" ⏎ ", "\n")) != 1: bad += 1; print("OLD not once in the returned text:", o[:80])
for n in news:
    if body.count(n.replace(" ⏎ ", "\n")) != 1: bad += 1; print("NEW not once in the present text:", n[:80])
print("entries: %d old wordings, %d new wordings; not matching: %d" % (len(olds), len(news), bad))
nums = ["K_same(D) < 1.009809", "1.010152", "1.010297", "1.010640", "K′ < 1.009281", "1.009273", "1.009271", "c₅ + 0.000946710", "4097/16777216", "442449/2147483648", "294957/2147483648", "4097/8388608", "16385/134217728", "264321/262144", "132153/131072", "11621040299/11519262720", "0.009808026"]
print("numbers of statements missing in either text:", [x for x in nums if x not in a or x not in body])
# the statements of section 1 (the quoted block lines) that differ between the two texts
la = [x for x in a.splitlines() if x.startswith("> ")]; lb = [x for x in body.splitlines() if x.startswith("> ")]
print("lines of the statements block: %d returned, %d now; changed lines begin:" % (len(la), len(lb)), [x[:28] for x, y in zip(la, lb) if x != y])
# quotations of the report
head = body.split("\n")[2]; sec3 = body[body.index("**By the referee's report**"):body.index("## 4. What is used")]
def norm(t): return t.replace("**", "")
R = norm(rep); missing = 0; total = 0
for part in (head, sec3):
    for m in re.finditer(r"\"([^\"]{25,})\"", part):
        q = norm(m.group(1)); total += 1
        if q not in R:
            # quotations that contain inner quotation marks are split by the pattern; test the pieces
            missing += 1; print("not found as one piece:", q[:90])
print("quotations of 25 characters or more tested against the report: %d; not found: %d" % (total, missing))
