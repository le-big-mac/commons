# Reader, fourth look: is each change of the third report in the new forms as it was given, and what else changed?
# usage: python -I -B rdr4_mends.py REPORT-C.md  ZERO-READ ZERO-NOW  EDGE-READ EDGE-NOW  WIDE-READ WIDE-NOW
import sys, re, difflib
rep = open(sys.argv[1], encoding="utf-8").read()
rd = lambda p: open(p, encoding="utf-8").read()
texts = {"third": (rd(sys.argv[2]), rd(sys.argv[3])), "first": (rd(sys.argv[4]), rd(sys.argv[5])), "second": (rd(sys.argv[6]), rd(sys.argv[7]))}
lines = rep.split("\n"); pairs = []; finding = None; i = 0
while i < len(lines):
    ln = lines[i]
    m = re.match(r"\*\*(\d+)\. (REQUIRED|SUGGESTED)\.", ln)
    if m: finding = int(m.group(1))
    m = re.match(r"\s*- \*\*Old:\*\* `(.*)`\s*$", ln)
    if m:
        old = m.group(1); j = i + 1
        while j < len(lines) and not re.match(r"\s*- \*\*New:\*\* `(.*)`\s*$", lines[j]): j += 1
        pairs.append((finding, old, re.match(r"\s*- \*\*New:\*\* `(.*)`\s*$", lines[j]).group(1))); i = j
    i += 1
print("Old/New pairs in the saved third report:", len(pairs))
E = {k: v[0] for k, v in texts.items()}; n_ok = 0
for (f, old, new) in pairs:
    where = [k for k, v in texts.items() if v[0].count(old) == 1]
    assert len(where) == 1, (f, old[:50], where)
    k = where[0]; made = new in texts[k][1]; n_ok += made
    print("finding %2d (%s addendum): New stands in the new form: %s   | %s" % (f, k, made, old[:70]))
    E[k] = E[k].replace(old, new)
print("in as given:", n_ok, "of", len(pairs))
for k in ("third", "first", "second"):
    a = E[k].split("\n"); b = texts[k][1].split("\n")
    print(); print("=== %s addendum: what the new form has beyond the form read with the pairs put in:" % k)
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal": continue
        n = max(i2 - i1, j2 - j1)
        for la, lb in zip(a[i1:i2] + [""] * (n - (i2 - i1)), b[j1:j2] + [""] * (n - (j2 - j1))):
            s2 = difflib.SequenceMatcher(None, la, lb, autojunk=False)
            for t, x1, x2, y1, y2 in s2.get_opcodes():
                if t != "equal":
                    print("  [%s] line %d:  WAS: %r" % (t, j1 + 1, la[x1:x2][:200])); print("            NOW: %r" % (lb[y1:y2][:260] + (" ..." if y2 - y1 > 260 else ""),))
