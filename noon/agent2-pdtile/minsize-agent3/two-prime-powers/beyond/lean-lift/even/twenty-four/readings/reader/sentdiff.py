# sentences (and table rows) that stand in the new file and not in the old, and the other way:  sentdiff.py OLD NEW
import sys, re
def units(path):
    t = open(path, encoding="utf-8").read()
    out = []
    for line in t.split("\n"):
        if line.startswith("|"):
            out.append(line.strip())
        else:
            out += [s.strip() for s in re.split(r"(?<=[.:;])\s+(?=[A-Z(\[\"*`0-9])", line) if s.strip()]
    return out
a, b = units(sys.argv[1]), units(sys.argv[2])
sa, sb = set(a), set(b)
print("== ONLY IN THE NEW FILE")
for s in b:
    if s not in sa: print("  + " + s)
print("== ONLY IN THE OLD FILE")
for s in a:
    if s not in sb: print("  - " + s)
