# The picture's diff after the first reading: the inserted stretches that hold a digit or a number word, pair of lines by pair of lines.
import difflib, re
lines = open("../changes-after-first-reading.picture.diff", encoding="utf-8").read().split("\n")
minus = [l[1:] for l in lines if l.startswith("-") and not l.startswith("---")]
plus = [l[1:] for l in lines if l.startswith("+") and not l.startswith("+++")]
print("removed lines:", len(minus), "; added lines:", len(plus))
for a, b in zip(minus, plus):
    wa, wb = a.split(" "), b.split(" ")
    sm = difflib.SequenceMatcher(None, wa, wb, autojunk=False)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag in ("replace", "insert"):
            new = " ".join(wb[j1:j2])
            old = " ".join(wa[i1:i2])
            print("  OLD:", old[:300])
            print("  NEW:", new[:700])
            print()
