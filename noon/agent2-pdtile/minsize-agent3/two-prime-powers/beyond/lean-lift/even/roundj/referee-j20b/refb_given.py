# Referee b, check (d): which text of the round is given a statement of which other.  My own program over the
# "Given" spans of the seven final texts: every italic span that begins "*Given" (bold stretches inside it kept),
# and every paragraph or list that begins "**Given**".  Each span is searched for the names of the six other texts.
import re, sys
EV = "/home/agent3/lean/lift-check/even/"
ROLES = ["T20", "R16a", "R16b", "R866", "R884", "R1244", "R1064"]
PATH = {r: EV + "round20/%s/result.final.md" % r.lower() for r in ROLES}
OTHERWORDS = ["table text", "this round", "first text on", "second text on", "text on the row", "text on (", "other text", "r16a/", "r16b/", "t20/", "r866/", "r884/", "r1244/", "r1064/"]

def given_spans(txt):
    spans = []
    i = 0
    n = len(txt)
    while True:
        j = txt.find("*Given", i)
        if j < 0:
            break
        if j > 0 and txt[j - 1] == "*":       # "**Given**": a paragraph head
            # take the paragraph and the list lines that follow it
            e = txt.find("\n\n", j)
            e = n if e < 0 else e
            spans.append(("para", j, txt[j - 1:e]))
            i = e
            continue
        k = j + 1
        while k < n:
            if txt.startswith("**", k):
                k2 = txt.find("**", k + 2)
                k = (k2 + 2) if k2 >= 0 else n
                continue
            if txt[k] == "*":
                break
            if txt[k] == "\n" and txt.startswith("\n\n", k):
                break
            k += 1
        spans.append(("italic", j, txt[j:k + 1]))
        i = k + 1
    return spans

edges = {}
for r in ROLES:
    txt = open(PATH[r], encoding="utf-8").read()
    sp = given_spans(txt)
    nit = sum(1 for s in sp if s[0] == "italic")
    npa = sum(1 for s in sp if s[0] == "para")
    print("==== %s: %d 'Given' spans (%d italic, %d paragraphs '**Given**'); 'Given' stands %d times in the file" % (r, len(sp), nit, npa, txt.count("Given")))
    for kind, pos, s in sp:
        line = txt.count("\n", 0, pos) + 1
        flat = " ".join(s.split())
        hits = []
        for o in ROLES:
            if o == r:
                continue
            for m in re.finditer(r"(?<![A-Za-z0-9])" + re.escape(o) + r"(?![0-9A-Za-z])", flat):
                hits.append((o, m.start()))
        for w in OTHERWORDS:
            for m in re.finditer(re.escape(w), flat):
                hits.append((w, m.start()))
        if not hits:
            continue
        # what statement is this the "Given" of: the 110 characters before the span on its line
        before = " ".join(txt[max(0, pos - 160):pos].split())
        print("  -- line %d (%s), after: ...%s" % (line, kind, before[-150:]))
        seen = set()
        for o, p in sorted(hits, key=lambda h: h[1]):
            ctx = flat[max(0, p - 90):p + 110]
            if (o, p // 60) in seen:
                continue
            seen.add((o, p // 60))
            print("       [%s] ...%s..." % (o, ctx))
            if o in ROLES:
                edges.setdefault((r, o), []).append(line)
print()
print("names of other texts of the round inside 'Given' spans (text -> named text: lines):")
for (a, b), ls in sorted(edges.items()):
    print("   %s -> %s : lines %s" % (a, b, sorted(set(ls))))
