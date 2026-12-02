import re
E = "/home/agent3/lean/lift-check/even/"
flat = lambda p: re.sub(r"\s+", " ", open(E + p, encoding="utf-8").read())
T = {"R20h": "round24d/r20h/", "R20a": "round24d/r20a/", "R20b": "round24d/r20b/", "Z20b": "round24d/z20b/"}
fin = {k: flat(v + "result.final.md") for k, v in T.items()}
names = ["T24", "R1644", "R1464", "R1284", "R10104", "R1266", "R1086", "R888", "P24", "R20h", "R20a", "R20b", "Z20b"]
print("(d) hits of each name (stem, case-sensitive, not preceded or followed by a letter or digit) in the four final texts of round24d:")
for k in fin:
    print("  %s:" % k, {n: len(re.findall(r"(?<![A-Za-z0-9])%s(?![A-Za-z0-9])" % n, fin[k])) for n in names if n != k})
def hits(k, pat, ctx=170, maxn=40, rx=False):
    t = fin[k]
    it = [(m.start(), m.end()) for m in re.finditer(pat if rx else re.escape(pat), t)]
    print("%s: %d hits of %r" % (k, len(it), pat))
    for i, (a, b) in enumerate(it[:maxn]):
        print("   [%d] ...%s>>>%s<<<%s..." % (i + 1, t[max(0, a - ctx):a], t[a:b], t[b:b + ctx]))
hits("R20a", "Z20b", 150)
hits("R20h", r"(?<![A-Za-z0-9])(T24|P24)(?![A-Za-z0-9])", 110, rx=True)
for num in ("501130", "500336", "497846", "497604", "3206100", "3206024"):
    print("  the number %s: R20h %d, R20a %d, R20b %d, Z20b %d hits" % (num, fin["R20h"].count(num), fin["R20a"].count(num), fin["R20b"].count(num), fin["Z20b"].count(num)))
