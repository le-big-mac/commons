# Second look: blockquotes and phrases of my part of the REVISED text against the final texts and the second-look copies;
# and a search of the whole revised text for sentences that may still tell the old state.
import re
E = "/home/agent3/lean/lift-check/even/"
def flat(p):
    return re.sub(r"\s+", " ", open(E + p, encoding="utf-8").read()).strip()
J = open(E + "round24e/j24/result.as-at-second-look.md", encoding="utf-8").read().split("\n")
texts = {"R20h": "round24d/r20h/", "R20a": "round24d/r20a/", "Z20b": "round24d/z20b/", "R20b": "round24d/r20b/", "T24": "round24e/t24/", "P24": "round24e/p24/", "R1644": "round24e/r1644/"}
fin = {k: flat(v + "result.final.md") for k, v in texts.items()}
sec = {k: flat(v + "result.as-at-second-look.md") for k, v in texts.items()}
other = {"N24": flat("round-n24/n24/result.final.md"), "Z20": flat("round24b/z20/result.final.md"), "U22": flat("round24b/u22/result.final.md"),
         "note": re.sub(r"\s+", " ", open("/home/agent3/pq2/rule/beyond-up-sets.md", encoding="utf-8").read()),
         "report-j24a": flat("round24e/report-referee-j24a.md"), "briefJ24": flat("round24e/brief-j24.md")}
def where(q):
    out = []
    for k in fin:
        a = q in fin[k]; b = q in sec[k]
        if a or b:
            out.append("%s[final:%s second-look:%s]" % (k, "yes" if a else "NO", "yes" if b else "NO"))
    for k in other:
        if q in other[k]:
            out.append(k)
    return out
print("== blockquotes ==")
for a, b in ((53, 110), (187, 228), (452, 485), (553, 575)):
    for ln in range(a - 1, b):
        L = J[ln]
        if L.startswith("> "):
            q = re.sub(r"\s+", " ", L[2:]).strip()
            w = where(q)
            print("line %d, %d characters, begins %r: %s" % (ln + 1, len(q), q[:60], "; ".join(w) if w else "NOT FOUND WHOLE"))
print("== phrases of 12 characters or more in my lines that stand in a final text and NOT in that text's second-look copy ==")
mylines = list(range(1, 31)) + list(range(34, 39)) + list(range(51, 54)) + list(range(61, 111)) + list(range(187, 229)) + list(range(452, 486)) + list(range(513, 533)) + list(range(534, 553)) + list(range(561, 576)) + list(range(584, 595))
seen = set(); nq = 0; nfound = 0; notfound = []
for ln in mylines:
    L = J[ln - 1]
    if L.startswith("> "):
        continue
    for m in re.finditer(r"[\"“]([^\"“”]{12,}?)[\"”]", L):
        q = re.sub(r"\s+", " ", m.group(1)).strip()
        if q in seen: continue
        seen.add(q); nq += 1
        hit = [k for k in fin if q in fin[k]]
        if hit or any(q in other[k] for k in other):
            nfound += 1
        else:
            notfound.append((ln, q))
        newer = [k for k in hit if q not in sec[k]]
        if hit and len(newer) == len(hit):
            print("  line %d: %r: final of %s, in no second-look copy of these" % (ln, q[:110], newer))
print("phrases met: %d; found in a final text of mine, N24, Z20, U22, the note, the other report or the brief: %d; not found: %d" % (nq, nfound, len(notfound)))
for ln, q in notfound:
    print("  not found, line %d: %r" % (ln, q[:150]))
print("== old state: lines of the whole revised text with certain words ==")
pats = [r"thirteen final texts", r"none of the thirteen", r"[Nn]obody has read", r"[Oo]ne form", r"three times", r"like this one", r"counted before me", r"twelve final texts", r"13205", r"\bonly:", r"are only\b", r"read by nobody", r"of this text: nobody", r"Of this text"]
full = [re.sub(r"\s+", " ", x) for x in J]
for p in pats:
    hits = [(i + 1, m.start()) for i, x in enumerate(full) for m in re.finditer(p, x)]
    print("  %r: %d hits" % (p, len(hits)))
    if p in (r"read by nobody",):
        continue
    for i, s in hits[:14]:
        x = full[i - 1]
        print("     line %d: ...%s..." % (i, x[max(0, s - 170):s + 150]))
