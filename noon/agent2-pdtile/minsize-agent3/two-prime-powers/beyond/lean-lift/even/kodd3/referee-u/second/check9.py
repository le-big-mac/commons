# (a) the two blocks that the word diff did not pair; (b) section 9: is each "Old" in the text as returned and each "New" in the text as it stands?
import re, difflib
A = open("/home/agent3/lean/lift-check/even/kodd3/u/result.as-returned.md").read()
B = open("/home/agent3/lean/lift-check/even/kodd3/u/result.md").read()
a = A.split("\n"); b = B.split("\n")
def wd(x, y, name):
    wa = re.findall(r"\S+|\s+", x); wb = re.findall(r"\S+|\s+", y)
    for t, x1, x2, y1, y2 in difflib.SequenceMatcher(None, wa, wb, autojunk=False).get_opcodes():
        if t != "equal": print("  %s: %s | OLD: %r | NEW: %r" % (name, t, "".join(wa[x1:x2])[:200], "".join(wb[y1:y2])[:300]))
wd(a[2], b[2], "Status")
print("section 5, first paragraph: new begins with the whole old paragraph:", b[165].startswith(a[150]), "; appended:", b[165][len(a[150]):])
body = B[:B.index("## 9. Changes after the referee's report")]
items = [l for l in b[b.index("## 9. Changes after the referee's report"):] if re.match(r"\d+\. ", l)]
print("items in section 9:", len(items))
bad = 0
for it in items:
    num = it.split(".")[0]
    olds = re.findall(r"Old: “(.*?)” New:", it); news = re.findall(r"New(?: \(nothing replaced\))?: (?:“(.*)”|(.*))$", it)
    for o in olds:
        if o not in A: bad += 1; print("  item", num, "OLD not found in the text as returned:", o[:120])
    for n1, n2 in news:
        n_ = n1 or n2
        n_ = n_.rstrip()
        if n_.endswith("…"):
            head = n_.split(" … ")[0].rstrip("…").strip()
            ok = head in body
        else: ok = n_ in body
        if not ok: bad += 1; print("  item", num, "NEW not found in the text as it stands:", n_[:160])
    if not olds and "nothing replaced" not in it: print("  item", num, "no Old parsed:", it[:160])
print("not found:", bad)
