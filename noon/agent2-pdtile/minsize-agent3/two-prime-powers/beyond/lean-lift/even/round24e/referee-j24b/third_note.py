# Third look: every quoted sentence of the passage on the three sections held against the section NAMED; and what each section says of its two readers.
import re
E = "/home/agent3/lean/lift-check/even/"
R = open(E + "round24e/j24/result.as-at-third-look.md", encoding="utf-8").read().split("\n")
note = open("/home/agent3/pq2/rule/beyond-up-sets.md", encoding="utf-8").read()
def sec(a, b):
    i = note.index("\n## %s." % a); j = note.index("\n## %s." % b)
    return re.sub(r"\s+", " ", note[i:j])
S = {"35": sec(35, 36), "36": sec(36, 37), "41": sec(41, 42)}
cur = None; n = 0; bad = 0
for ln in range(72, 93):
    L = R[ln]
    m = re.match(r"\*\*Section (\d+),", L)
    if m: cur = m.group(1)
    if L.startswith("**So, for the three together"): cur = None
    qs = []
    if L.startswith("> "):
        qs.append(re.sub(r"\s+", " ", L[2:]).strip())
    else:
        qs += [re.sub(r"\s+", " ", x).strip() for x in re.findall(r"“([^”]{12,})”", L)]
        # straight quotation marks inside the plain sentences (not inside curly ones)
        plain = re.sub(r"“[^”]*”", " ", L)
        qs += [re.sub(r"\s+", " ", x).strip() for x in re.findall(r"\"([^\"]{20,})\"", plain)]
    for q in qs:
        n += 1
        w = [k for k in S if q in S[k]]
        ok = (cur in w) if cur else bool(w)
        if not ok: bad += 1
        print("line %d (section named: %s): in section(s) %s %s | %s" % (ln + 1, cur, w, "" if ok else "<-- NOT in the section named", q[:90]))
print("quoted sentences held: %d; not in the section named: %d" % (n, bad))
for k in S:
    t = S[k]
    print("== section %s: first words: %s" % (k, t[t.index("Before this went up") - 0: t.index("Before this went up") + 140] if "Before this went up" in t else t[:200]))
    for p in (r"\*The words\.\*", r"\*The numbers\.\*", r"refereed no mathematics", r"did not referee", r"not referee", r"refereed", r"\*\*Given\.\*\*", r"asked"):
        hs = [m.start() for m in re.finditer(p, t)]
        print("   %r: %d hits" % (p, len(hs)))
        if p in (r"\*The words\.\*", r"\*The numbers\.\*", r"refereed no mathematics", r"did not referee", r"not referee"):
            for a in hs[:4]:
                print("        ...%s..." % t[max(0, a - 230):a + 330])
