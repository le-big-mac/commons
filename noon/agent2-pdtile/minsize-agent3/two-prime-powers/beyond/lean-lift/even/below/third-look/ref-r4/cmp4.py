# Which paragraphs of Statement 4 (statement and proof) differ between the copy as at the second looks and the final text.
import sys
old = open(sys.argv[1], encoding="utf-8").read().split("\n")
new = open(sys.argv[2], encoding="utf-8").read().split("\n")

def block(lines, start, stop):
    i = [k for k, l in enumerate(lines) if l.startswith(start)]
    assert len(i) == 1, (start, len(i))
    j = [k for k, l in enumerate(lines) if l.startswith(stop) and k > i[0]]
    assert j, stop
    return [l for l in lines[i[0]:j[0]] if l.strip()]

for name, start, stop in (("statement", "**Statement 4 (the Rules", "**Remark T26"), ("proof", "**Proof of Statement 4.**", "*Less sure:*")):
    try:
        o = block(old, start, stop)
    except AssertionError:
        o = block(old, start, "## 3." if name == "statement" else "*Less sure:*")
    n = block(new, start, stop)
    print(name, ": paragraphs old", len(o), "new", len(n))
    for k in range(max(len(o), len(n))):
        a = o[k] if k < len(o) else ""
        b = n[k] if k < len(n) else ""
        head = b[:28].replace("\n", " ")
        print("   %2d %-30s %s" % (k, head, "same" if a == b else "CHANGED (old %d chars, new %d chars)" % (len(a), len(b))))
