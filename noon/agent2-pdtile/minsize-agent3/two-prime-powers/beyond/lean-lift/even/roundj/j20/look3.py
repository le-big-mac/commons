# Role J20, last replacements: the sentences that the two second reports name, each looked up at its source
# (line breaks taken out; the count of places, and the surroundings of the first place).
import sys
EV = "/home/agent3/lean/lift-check/even/"
def flat(p):
    return " ".join(open(EV + p, encoding="utf-8").read().split())
LOOK = [
 ("round20/brief-rows20-COMMON.md", "So, given the two texts, the row (16,2,2) is closed with its exact number; that last line is mine and no referee has read it."),
 ("round20/r16a/result.final.md", "Given the two texts the row is closed at 34434, and 34434 occurs only under (4,4,4,4,4)."),
 ("round20/r16a/result.as-returned.md", "It follows from any Lemma N20 that has |N′(B)| > 2106 only for such full groups"),
 ("round20/r16a/result.as-returned.md", "the row is closed for B as soon as |N′(B)| ≤ 2106"),
 ("round20/r16a/result.final.md", "32328 + 2076 = 34404"),
 ("round20/r16a/result.final.md", "A number of a numbered statement changed: Fact E20 (ii)"),
 ("round20/r16a/result.final.md", "A test of Remark W20‴ beyond the brief's multiset and the family of the record"),
 ("round20/r16a/result.final.md", "56 needs j_1 < j_1′"),
 ("round19/t18/result.as-returned.md", "(6): O = ∅"),
 ("round19/t18/result.final.md", "(6): O = ∅"),
 ("round20/r884/result.final.md", "nothing of (a) is used here"),
 ("round20/r1064/result.final.md", "((4944, 672, 2076), 34332)"),
 ("round20/r1064/result.final.md", "On the road U + N the row is closed by \"|N′(B)| ≤ 2178 for every multiset of twenty elements\" alone (26640 + 4944 + 672 + 2178 = 34434), without Lemma C and without the 2076 of Lemma N20 (c)."),
 ("round20/t20/result.final.md", "means, by the definition of a full group (Q3 §1): B lies in one class modulo 5^(i−1) and its classes modulo 5^i are five, with the sizes s."),
 ("round20/r16a/result.final.md", "A multiset is *one full group s at level i of 5* if it lies in one class modulo 5^(i−1) and its classes modulo 5^i have the five sizes s."),
 ("round20/t20/result.final.md", "The 128, the 2178 and its \"exactly if\" stand, because max(128, 20 + 6) = 128."),
 ("round20/r16a/result.final.md", "> 2076 only"),
 ("round20/r16b/result.final.md", "> 2076 only"),
 ("roundj/j20/result.as-returned.md", "In the 50 cut blocks 58 equalities"),
]
w = int(sys.argv[1]) if len(sys.argv) > 1 else 170
for p, stem in LOOK:
    t = flat(p)
    k = t.count(stem)
    i = t.find(stem)
    ctx = "" if i < 0 else t[max(0, i - w):i + len(stem) + w]
    print("%d place(s) in %s: %s" % (k, p, stem[:110] + (" …" if len(stem) > 110 else "")))
    if ctx:
        print("      ...%s..." % ctx)
