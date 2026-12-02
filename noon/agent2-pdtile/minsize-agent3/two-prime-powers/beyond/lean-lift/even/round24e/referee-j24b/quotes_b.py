# Every blockquote of my part of the joined text, and every short quoted phrase of my part, held against the final texts
# and against the copies of the second looks (line breaks taken out).
import re, sys, difflib
E = "/home/agent3/lean/lift-check/even/"
def flat(p):
    return re.sub(r"\s+", " ", open(E + p, encoding="utf-8").read()).strip()
J = open(E + "round24e/j24/result.as-returned.md", encoding="utf-8").read().split("\n")
texts = {
 "R20h": "round24d/r20h/", "R20a": "round24d/r20a/", "Z20b": "round24d/z20b/", "R20b": "round24d/r20b/",
 "T24": "round24e/t24/", "P24": "round24e/p24/",
}
fin = {k: flat(v + "result.final.md") for k, v in texts.items()}
sec = {k: flat(v + "result.as-at-second-look.md") for k, v in texts.items()}
ret = {k: flat(v + "result.as-returned.md") for k, v in texts.items()}
other = {
 "N24": flat("round-n24/n24/result.final.md"),
 "brief24b": flat("round24b/brief-twenty-four-b-COMMON.md"),
 "brief24e": flat("round24e/brief-twenty-four-e-COMMON.md"),
 "brief24d": flat("round24d/brief-twenty-four-d-COMMON.md"),
 "briefJ24": flat("round24e/brief-j24.md"),
}
def where(q):
    out = []
    for k in fin:
        a = q in fin[k]; b = q in sec[k]; c = q in ret[k]
        if a or b or c:
            out.append("%s[final:%s second-look:%s as-returned:%s]" % (k, "yes" if a else "NO", "yes" if b else "NO", "yes" if c else "NO"))
    for k in other:
        if q in other[k]:
            out.append(k)
    return out
def lcp(q, t):
    # the longest prefix of q that stands in t
    lo, hi = 0, len(q)
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if q[:mid] in t:
            lo = mid
        else:
            hi = mid - 1
    return lo
print("== blockquotes (lines of the joined text beginning with '> ') in the line ranges of my part ==")
ranges = [(142, 158, "blocks (10) to (12)"), (311, 331, "part 3"), (384, 398, "part 4, N24 and the four lists")]
for a, b, name in ranges:
    for ln in range(a - 1, b):
        L = J[ln]
        if L.startswith("> "):
            q = re.sub(r"\s+", " ", L[2:]).strip()
            w = where(q)
            print("line %d (%s), %d characters: %s" % (ln + 1, name, len(q), "; ".join(w) if w else "NOT FOUND WHOLE in any text"))
            if not w or any("NO" in x for x in w):
                for k in fin:
                    for nm, T in (("final", fin[k]), ("second-look", sec[k]), ("as-returned", ret[k])):
                        n = lcp(q, T)
                        if n > 60 and n < len(q):
                            print("      in %s %s: the first %d characters stand; then the quote has: ...%s|%s..." % (k, nm, n, q[max(0, n - 50):n], q[n:n + 110]))
print()
print("== short quoted phrases (between double quotation marks, straight or curly, 12 characters or more) in the lines of my part ==")
mylines = list(range(3, 4)) + list(range(7, 14)) + list(range(18, 21)) + list(range(26, 29)) + list(range(34, 39)) + list(range(142, 159)) + list(range(311, 332)) + list(range(359, 368)) + list(range(370, 371)) + list(range(373, 382)) + list(range(392, 406)) + list(range(407, 412)) + list(range(417, 426))
seen = set()
for ln in mylines:
    L = J[ln - 1]
    if L.startswith("> "):
        continue
    for m in re.finditer(r"[\"“]([^\"“”]{12,}?)[\"”]", L):
        q = re.sub(r"\s+", " ", m.group(1)).strip()
        if q in seen:
            continue
        seen.add(q)
        w = where(q)
        print("line %d: \"%s\"\n      -> %s" % (ln, q if len(q) < 230 else q[:110] + " [...] " + q[-90:], "; ".join(w) if w else "NOT FOUND in any of the texts searched"))
