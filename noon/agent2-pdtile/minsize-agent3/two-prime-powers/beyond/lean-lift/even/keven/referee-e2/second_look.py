# Second look: (a) the author's number E[values of the parity of r of D mod 175 | the signs at 1 do not cancel] = 4228865/4194304,
# from my own evaluator; (b) quotes of E1's referee in the text's section 5 found word for word in that report.
import sys
from fractions import Fraction as F
sys.path.insert(0, "/home/agent3/lean/lift-check/even/keven/referee-e2")
from rkm import analyse_m
rec = [5104, 6075, 9479, 17502, 24840, 26253, 45201, 48600, 102870, 110835, 111555, 125550]
a0 = analyse_m([((3*b) % 175, 2) for b in rec], 175)             # the signs at 1 cancel: the record modulo 175
a1 = analyse_m([(1, 2)] + [((3*b) % 175, 2) for b in rec], 175)  # all of D modulo 175
cond = 2*a1["Ksame"] - a0["Ksame"]
print("K_same(record mod 175) =", a0["Ksame"], " K_same(D mod 175) =", a1["Ksame"], " K_other:", a0["Kother"], a1["Kother"])
print("E[values of the parity of r of D mod 175 | signs at 1 do not cancel] =", cond, " equals 4228865/4194304:", cond == F(4228865, 4194304))
print("record/2 + that/2 =", F(9876481, 8388608)/2 + cond/2, " equals 18334211/16777216:", F(9876481, 8388608)/2 + cond/2 == F(18334211, 16777216))
quotes = ["Its Lemma 1 is the same statement as E1's Lemma 1, with the middle term v_d(D₀) that E1 has in Proposition C (ii). They agree exactly.",
 "Its Lemma 2 is E1's (★) with F̃ (its D⁺ with the signs of D₁ reversed); its last sentence is E1's Proposition C (i). They agree.",
 "Its Lemma 5 (0) says the signs add up to 0 at every residue modulo d, for d > 1. That is stronger than E1's Lemma 2, which E1's proof also gives without stating it. The two agree where they overlap.",
 "Its Theorem 1 is the set equality that E1's (i) to (iii) give as an inequality.",
 "Numbers that agree exactly. n = 1: 1.014671. n = 2: 1.139148. n = 4: 1.108029. The same formula σ₀ + c_n·(K̄ − 1), and the same σ₀ = 0.014671, K̄ = 1.248953, κ_odd = 0.660888.",
 "Both have constant signs and probability at most 1/4.",
 "For n = 3, E1 has 1.179893 with K_odd granted; E2 has 1.143339 without K_odd, because all divisors at which three elements vanish have one level of 3. E2's is the sharper bound; the two do not contradict each other.",
 "read its statements only, not its proofs"]
rep = open("/home/agent3/lean/lift-check/even/keven/report-referee-e1.md", encoding="utf-8").read()
import re
norm = lambda s: re.sub(r"[*`]", "", re.sub(r"\s+", " ", s))
R = norm(rep)
for q in quotes: print("found word for word" if norm(q) in R else "NOT FOUND", "|", q[:70])
# quotes of my own report in the text
mine = open("/home/agent3/lean/lift-check/even/keven/report-referee-e2.md", encoding="utf-8").read(); Mn = norm(mine)
txt = open("/home/agent3/lean/lift-check/even/keven/e2/result.md", encoding="utf-8").read()
head = txt.split("## 9. Changes after the referee's report")[0]
# every double-quoted passage in the paragraphs that speak of the referee
paras = [p for p in head.split("\n") if p.startswith("**After the referee.**") or "The referee's tests" in p or p.startswith("    - *") or "What the line takes from" in p or "*The K_odd base text's*" in p or "From below (a remark" in p or p.startswith("- **`quarter/one/result.md`**")]
bad = 0; n = 0
for p in paras:
    for q in re.findall(r"\"([^\"]{25,})\"", p):
        n += 1
        if norm(q) not in Mn and norm(q) not in R:
            bad += 1; print("quote not found in my report:", q[:160])
print("quoted passages of 25 characters or more checked:", n, " not found:", bad)
