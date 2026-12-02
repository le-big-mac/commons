# Statement 12 of R20h (and Statement 11, and the "Given" of Statement 5, and the first sentence / part 0 lines on Statement 12):
# the final text against the copy of the second looks, sentence piece by sentence piece.
import re, difflib, sys
E = "/home/agent3/lean/lift-check/even/"
def para(p, start, stop):
    t = open(E + p, encoding="utf-8").read()
    i = t.index(start); j = t.index(stop, i + len(start))
    return re.sub(r"\s+", " ", t[i:j]).strip()
def pieces(s):
    return [x for x in re.split(r"(?<=[.;:)])\s+", s) if x]
def show(name, a, b):
    A, B = pieces(a), pieces(b)
    sm = difflib.SequenceMatcher(None, A, B, autojunk=False)
    print("== %s: second look %d characters, final %d characters ==" % (name, len(a), len(b)))
    same = True
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            continue
        same = False
        print("  [%s]" % tag)
        if i2 > i1:
            print("     second look: " + " ".join(A[i1:i2]))
        if j2 > j1:
            print("     final      : " + " ".join(B[j1:j2]))
    if same:
        print("  no difference")
S = "round24d/r20h/result.as-at-second-look.md"; F = "round24d/r20h/result.final.md"
show("R20h Statement 12", para(S, "**Statement 12 (the whole row)", "## 2. The proofs"), para(F, "**Statement 12 (the whole row)", "## 2. The proofs"))
if len(sys.argv) > 1:
    show("R20h Statement 11", para(S, "**Statement 11 (the twelve lists", "**Statement 12 (the whole row)"), para(F, "**Statement 11 (the twelve lists", "**Statement 12 (the whole row)"))
    show("R20h Statement 5 up to the first table", para(S, "**Statement 5 (Theorem 1", "So, by list (the number in bold"), para(F, "**Statement 5 (Theorem 1", "So, by list (the number in bold"))
    show("R20h Statement 6", para(S, "**Statement 6 (Theorem 2", "**Statement 7 ("), para(F, "**Statement 6 (Theorem 2", "**Statement 7 ("))
    S2 = "round24d/r20a/result.as-at-second-look.md"; F2 = "round24d/r20a/result.final.md"
    show("R20a Theorem R24", para(S2, "**11. Theorem R24", "**12. Lemma III"), para(F2, "**11. Theorem R24", "**12. Lemma III"))
    show("R20a Remark R24''", para(S2, "**13. Remark R24", "## 2. The proofs"), para(F2, "**13. Remark R24", "## 2. The proofs"))
    show("R20a part 0 item 5", para(S2, "5. **Who has 501954**", "*Which numbered hypotheses"), para(F2, "5. **Who has 501954**", "*Which numbered hypotheses"))
    show("R20a Proposition 1, Lemma I24", para(S2, "**1. Proposition 1", "**3. Lemma Q"), para(F2, "**1. Proposition 1", "**3. Lemma Q"))
    show("R20a Lemma Y20", para(S2, "**10. Lemma Y20", "**11. Theorem R24"), para(F2, "**10. Lemma Y20", "**11. Theorem R24"))
    S3 = "round24d/z20b/result.as-at-second-look.md"; F3 = "round24d/z20b/result.final.md"
    show("Z20b Statements 3^0 and 3", para(S3, "**Statement 3⁰", "**Statement 4 ("), para(F3, "**Statement 3⁰", "**Statement 4 ("))
    show("Z20b Statements 9 and 10 with 'What the two numbers rest on'", para(S3, "**Statement 9 (Z2)", "**Statement 11 ("), para(F3, "**Statement 9 (Z2)", "**Statement 11 ("))
