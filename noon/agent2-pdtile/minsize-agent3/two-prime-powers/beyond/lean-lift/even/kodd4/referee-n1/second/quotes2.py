import re
rep = re.sub(r"\s+", " ", open("report-referee-n1.md", encoding="utf8").read().replace("**", ""))
txt = open("n1/result.md", encoding="utf8").read()
qs = ["I found no gap in the proofs of Theorem 1, Corollary 2 or Lemmas 1 to 5, and no system above the family or above either claimed bound. One statement fails as worded: Observation 3 (b), which the theorem does not use. The other changes are wording.",
 "I read `const.py` and `order4.py` whole. I did not read `chk.py`, `lex.py`, `sysn.py`, `sysall.py`, `big.py`, `order_bad.py`, `ex313.py`, `patch*.py` or `part*.md`; I only compared their outputs with the tables. I reran none of them.",
 "`kodd4/n2/`, `kodd3/t/`, the referees' folders, any `expect*` or `score*` file, `brief-kodd4-n2.md`, `report-n1.md`.",
 "head, U2, U5 with its proof, and a grep of its changes", "head, the definition of systems, Conjecture N, the statement of Theorem 7, and 2.5.",
 "checked only by a grep of u and s for the words; `kodd3/t` cannot be checked by me. Nothing was searched in print.",
 "no system on more than seven primes; Lemma 3 by signings up to eight vertices; Lemma 5's sums in floating point and on finite ranges. For all primes the estimate stands on my reading of the hand proof.",
 "Not checked: the text's clock times, run lengths and its §8.", "I did not referee Theorem 7."]
for q in qs: print("in the present text:", q in txt, "; in my report (bold marks removed):", q in rep, ";", q[:70])
# numbers of the paragraph "What the referee's tests add": each number with a comma or a decimal point must occur in my report
p = next(l for l in txt.split("\n") if l.startswith("**What the referee's tests add"))
nums = sorted(set(re.findall(r"\d[\d,]*\.\d+|\d{1,3}(?:,\d{3})+|\b\d{2,}\b", p)))
missing = [x for x in nums if x not in rep]
print("numbers in the paragraph:", len(nums), "; not found in my report:", missing)
p0 = next(l for l in txt.split("\n") if l.startswith("**Status after the referee"))
print("status paragraph length:", len(p0))
