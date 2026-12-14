# Reader, second look: is each change of the first report in the third form as it was given?
# usage: python -I -B rdr2_mends.py REPORT.md FORM-READ.md THIRD-FORM.md
import sys, re, difflib
rep = open(sys.argv[1], encoding="utf-8").read()
old_text = open(sys.argv[2], encoding="utf-8").read()
new_text = open(sys.argv[3], encoding="utf-8").read()
lines = rep.split("\n")
pairs = []
finding = None
i = 0
while i < len(lines):
    ln = lines[i]
    m = re.match(r"\*\*(\d+)\. (REQUIRED|SUGGESTED)\.", ln)
    if m:
        finding = int(m.group(1))
    m = re.match(r"\s*- \*\*Old:\*\* `(.*)`\s*$", ln)
    if m:
        old = m.group(1)
        j = i + 1
        while j < len(lines) and not re.match(r"\s*- \*\*New:\*\* `(.*)`\s*$", lines[j]):
            j += 1
        new = re.match(r"\s*- \*\*New:\*\* `(.*)`\s*$", lines[j]).group(1)
        pairs.append((finding, old, new))
        i = j
    i += 1
print("Old/New pairs in the saved report:", len(pairs))
E = old_text
for (f, old, new) in pairs:
    n_old_before = old_text.count(old)
    made = new in new_text
    gone = old not in new_text or old in new      # an Old that is the head of its New still stands inside it
    print("finding %2d: Old stood %d time(s) in the form read; New stands in the third form: %s; Old gone: %s   | %s" % (f, n_old_before, made, gone, old[:60]))
    if n_old_before == 1:
        E = E.replace(old, new)
# what else changed: the form read with every pair applied, against the third form
a = E.split("\n"); b = new_text.split("\n")
print()
print("lines of the third form that are not the form read with the pairs put in:")
sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == "equal":
        continue
    for la, lb in zip(a[i1:i2] + [""] * (max(i2 - i1, j2 - j1) - (i2 - i1)), b[j1:j2] + [""] * (max(i2 - i1, j2 - j1) - (j2 - j1))):
        if False:
            break
        # show the words that differ inside the line
        s2 = difflib.SequenceMatcher(None, la, lb, autojunk=False)
        for t, x1, x2, y1, y2 in s2.get_opcodes():
            if t != "equal":
                print("  [%s] line %d:  WAS: %r" % (t, j1 + 1, la[x1:x2][:400]))
                print("            NOW: %r" % (lb[y1:y2][:1500],))
