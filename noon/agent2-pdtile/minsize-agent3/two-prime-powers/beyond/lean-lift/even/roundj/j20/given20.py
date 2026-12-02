# Role J20: what R16a's Corollary R20-T quotes of T20's Lemma N20 (b), (c) and Lemma C20 (5) in its "Given",
# held against T20's final text, its copy as at the second looks and its copy as returned (bold marks taken out).
import re, json
EV = "/home/agent3/lean/lift-check/even/"
q = json.load(open("quotes20.json", encoding="utf-8"))
blk = q["R16a-R20T"]["lines"][0]
m = re.search(r"\(`round20/t20/result\.final\.md`\)\*\*: \"(.*?)\", with the clause of its Lemma C20 \(5\) that \(b\) names \(\"(.*?)\" one of the seven\)", blk)
assert m
pieces = [p.strip() for p in m.group(1).split(" … ")] + [m.group(2).strip()]
# (b) and (c) are two items in T20; the corollary quotes them in one run: cut at the beginning of (c)
pieces = [x.strip() for p in pieces for x in re.split(r"(?= \(c\) otherwise)", p)]
def flat(p):
    return " ".join(open(p, encoding="utf-8").read().replace("**", "").split())
copies = {"final": flat(EV + "round20/t20/result.final.md"), "as at the second looks": flat(EV + "round20/t20/result.as-at-second-look.md"),
          "as returned": flat(EV + "round20/t20/result.as-returned.md")}
print("the pieces that Corollary R20-T quotes of T20 in its 'Given': %d" % len(pieces))
for p in pieces:
    pp = p.replace("**", "")
    print("   in T20 final / as at the second looks / as returned: %s / %s / %s   | %s" %
          tuple(["yes (%d)" % c.count(pp) if pp in c else "NO" for c in copies.values()] + [p[:110] + (" …" if len(p) > 110 else "")]))
    assert pp in copies["final"]
print("ASSERTED: each piece stands in T20's final text (bold marks aside)")
# the two sentences of Lemma N20 that the four other row texts take, in T20's own words
t = copies["final"]
for s in ["For every multiset B of twenty elements |N′(B)| ≤ 2178 = 2050 + 128", "So |N′(B)| > 2076 only if B is one full group (4,4,4,4,4) at a level of 5"]:
    print("   T20 final has %d time(s): %s" % (t.count(s), s))
    assert t.count(s) == 1

# T20's Remark H quotes R16a's Hypothesis H: does the quoted sentence stand in R16a's final text?
h = q["T20-H"]["lines"][0]
m = re.search(r'states: "(Every multiset B of twenty elements with first split \(16,2,2\) that is NOT one full group at a level of 5 with sizes in H20 has \|N′\(B\)\| ≤ 2106)"', h)
assert m
r16a = flat(EV + "round20/r16a/result.final.md")
r16r = flat(EV + "round20/r16a/result.as-returned.md")
print("   the sentence that T20's Remark H quotes as R16a's Hypothesis H stands in R16a's final text %d time(s), in its copy as returned %d time(s)" % (r16a.count(m.group(1)), r16r.count(m.group(1))))
assert r16a.count(m.group(1)) >= 1 and r16r.count(m.group(1)) >= 1

# ------------------------------------------------------------------ added after the referees' reports
# (referee j20b's argument) the two statements from which the row (16,2,2) closes by one sum: do they stand in the
# copies AS RETURNED of the two texts, and in the copies as at the second looks?
print()
print("added after the reports: the two statements of referee j20b's argument, in the three copies of their texts")
def raw(pth):
    return " ".join(open(pth, encoding="utf-8").read().split())
S = [("R16a", "r16a", "**Theorem R20 (the row (16,2,2)).** *Given: Proposition 1, Lemmas I20, W20, H20, N20h; for \"attained\" the count of part 3.* Let B be a multiset of twenty elements on an odd modulus whose 3-split is (16,2,2). Then Bad(B) \\ F_0(B) ⊂ T ∪ S ∪ W ∪ N′(B) with |T| = 22880, |S| ≤ 544, |W| ≤ 4·(2208 + s_C), s_C ≤ 18, and:"),
     ("R16a", "r16a", "- (i) **always: at most 22880 + 8832 + 4·s_C + |S| + |N′(B)| ≤ 32328 + |N′(B)| bad signings outside F_0(B)**;"),
     ("R16a", "r16a", "- (ii) **if B is one full group (4,4,4,4,4) at a level of 5: at most 34434 outside F_0(B), that is at most 219190 bad signings of 1048576, and this is attained** (the brief's multiset: 22880 + 8832 + 544 + 2178);"),
     ("R16a", "r16a", "A multiset is *one full group s at level i of 5* if it lies in one class modulo 5^(i−1) and its classes modulo 5^i have the five sizes s."),
     ("T20", "t20", "For every multiset B of twenty elements **|N′(B)| ≤ 2178 = 2050 + 128**"),
     ("T20", "t20", "- So |N′(B)| > 2076 only if B is one full group (4,4,4,4,4) at a level of 5;")]
for name, r, sent in S:
    row = []
    for cp in ["result.final.md", "result.as-at-second-look.md", "result.as-returned.md"]:
        row.append(raw(EV + "round20/%s/%s" % (r, cp)).count(sent))
    print("   %-5s final / second looks / as returned: %d / %d / %d   | %s" % (name, row[0], row[1], row[2], sent[:100] + (" …" if len(sent) > 100 else "")))
    assert row[0] == 1 and row[2] == 1, (name, sent[:40], row)
print("ASSERTED: each of the six stands once in the final text and once in the copy as returned of its text")

# ------------------------------------------------------------------ added for the last replacements
# who had, before the reports on this text, that the two texts as returned close the row (16,2,2)
print()
print("added for the last replacements: the sentences on the closing of (16,2,2) from the two texts, each at its source")
T = [("round20/brief-rows20-COMMON.md", "So, given the two texts, the row (16,2,2) is closed with its exact number; that last line is mine and no referee has read it."),
     ("round20/r16a/result.final.md", "Given the two texts the row is closed at 34434, and 34434 occurs only under (4,4,4,4,4)."),
     ("round20/r16a/result.as-returned.md", "It follows from any Lemma N20 that has |N′(B)| > 2106 only for such full groups"),
     ("round20/r16a/result.as-returned.md", "the row is closed for B as soon as |N′(B)| ≤ 2106"),
     ("round20/r16a/result.final.md", "with T20's (c): 32328 + 2076 = 34404"),
     ("round19/t18/result.as-returned.md", "(6): O = ∅")]
for pth, sent in T:
    k = raw(EV + pth).count(sent)
    print("   %d place(s) in %s: %s" % (k, pth, sent))
    assert k == 1
for pth in ["round20/r16a/result.final.md", "round20/r16b/result.final.md"]:
    for stem in ["> 2076 only", "2076 unless"]:
        print("   the stem %r in %s: %d" % (stem, pth, raw(EV + pth).count(stem)))
