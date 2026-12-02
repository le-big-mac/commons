# usage: hits.py FILE PATTERN [context]   (line breaks taken out; PATTERN a plain string unless it begins with re:)
import sys, re
f, pat = sys.argv[1], sys.argv[2]
ctx = int(sys.argv[3]) if len(sys.argv) > 3 else 160
t = re.sub(r"\s+", " ", open(f).read())
if pat.startswith("re:"):
    it = [(m.start(), m.end()) for m in re.finditer(pat[3:], t)]
else:
    it = []
    i = t.find(pat)
    while i >= 0:
        it.append((i, i + len(pat)))
        i = t.find(pat, i + 1)
print("%s: %d hits of %r" % (f.split("even/")[-1], len(it), pat))
for k, (a, b) in enumerate(it):
    print("  [%d] ...%s>>>%s<<<%s..." % (k + 1, t[max(0, a - ctx):a], t[a:b], t[b:b + ctx]))
