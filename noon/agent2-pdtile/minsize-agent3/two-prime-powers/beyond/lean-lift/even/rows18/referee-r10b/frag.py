import sys
T14 = open("../../fifteen/t14/result.final.md", encoding="utf-8").read()
T18 = open("../../round19/t18/result.final.md", encoding="utf-8").read()
checks = [("T14", T14, "ADDED AFTER THE FIRST REFEREE'S REPORT: the statement and the argument are the referee's"),
          ("T14", T14, ", written out and checked line by line by me, tested by me"),
          ("T14", T14, "; read since by the first referee, whose argument it is, at its second look"),
          ("T14", T14, "is not an independent reading of the argument"),
          ("T14", T14, "*Given: Lemma N14 with its proof (as changed after the reports); (F1); (H).*"),
          ("T14", T14, "|N′(B)| ≤ 22 if N_5 = ∅"),
          ("T18", T18, "ADDED AFTER THE REPORTS: the first referee's"),
          ("T18", T18, "; written out and checked by me; tested by me (part 3); read since by the first referee, whose statements they are, at its second look"),
          ("T18", T18, ", which is not an independent reading"),
          ("T18", T18, "*Given: Lemma N18 with its proof; Lemma C18 (5); Tool 1 and (F1) in both directions.*"),
          ("T18", T18, "No number of Lemmas C18, N18, K6, 666, E666 or of Theorem M changed"),
          ("T18", T18, "need some of their pieces handled together, as Lemma E666 does for (6,6,6)"),
          ("T18", T18, "seventeen")]
for name, text, frag in checks:
    print("%s: %d time(s): %s" % (name, text.count(frag), frag))
i = T18.find("**Proof of Remark N18′.**")
print(T18[i:i + 3800])
