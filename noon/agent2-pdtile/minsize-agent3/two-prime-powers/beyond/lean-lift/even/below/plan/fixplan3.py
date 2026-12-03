# second set of replacements in plan-below.md (each must match exactly once)
p = open('plan-below.md').read()
reps = [
 ("The recursion is stable (no compounding: the bound falls from m = 40 on and settles), and its fixed points are those of kpairs' Theorem 6, so that text is the model.",
  "The recursion is stable (no compounding: with S1 the bound falls from m = 40 on and settles), and the fixed point of its heavy row (m−4,2,2) is the finite form of the condition that binds in kpairs' P3, Theorem 6, as the combination text tells it; so that text is the model."),
 ("This is the finite form of the condition for \"a first layer of two pairs\" that binds in kpairs' Theorem V (s + 1/8 + T3S + κ₃/4 ≤ κ; `combination-pairs.final.md`, \"What holds the bound now\", read).",
  "The row (m−4,2,2) is the finite form of the condition for \"a first layer of two pairs\" that binds among the conditions of P3's Theorem 6 (s + 1/8 + T3S + κ₃/4 ≤ κ; `combination-pairs.final.md`, \"What holds the bound now\", read; P3 itself not opened)."),
 ("(`small1.out`; L may be taken to be the least common multiple of the fully live divisors prime to 3, which makes the classes larger)",
  "(`small1.out`; my remark, not checked by anyone: L may be taken to be the least common multiple of the fully live divisors prime to 3, which makes the classes larger)"),
 ("never below the exact values (`check24.out`).",
  "never below the exact values (`check24.out`). By exact counts (`test_rules.py`, `test_rules-2.out`: 30000 multisets of 9 to 14 elements with repeated elements on ten odd moduli, every signing, every divisor) no piece of the rules is exceeded; of the pieces that are mine it met signings for the odd III, for (R5) (equality in 979 cases), for the rule for os (656 cases with a count, largest count/bound 0.769) and for b(m); **it met no signing of II outside E at all**, so S′, rule D and (R6) are not tested by it. For rule D one designed multiset of twenty-two elements on Z_15 with first split (10,10,2) (`test_d22.out`): 4 signings of II with three different class sums (rule D allows 8192, (R4)'s least t allows 32), 396 signings of II outside E and outside sum 0, |E| = 88200 as the formula has it, |N′| = 7692 where NP(22) = 8206."),
 ("**What would make me drop the route:** a multiset of 26 ≤ m ≤ 64 elements with |N′| > 0.0034766·2^m, or of more with |N′| > 0.04·C(m, m/2) (then no constant closes the heavy rows as the Rules count them);",
  "**What would make me drop the route:** a multiset of m ≥ 100 elements with |N′| > 0.04·C(m, m/2) (then the heavy rows do not close as the Rules count them: the fixed point passes the room); a multiset of 40 to 64 elements with |N′| well above 0.0034766·2^m (one above 0.0046355·2^m would contradict the joining or Theorem V (a) itself);"),
 ("- **Not read by anyone here:** T18, T20, T22, N22; N24 beyond its first statements; `quarter/one`, `quarter/three` (the facts on few elements); `kconst`, `keven`, `kwall` role texts; P3; sections 20, 35, 36, 41, 43 to 48 of the note; `signs-where-it-stands.md`; any referee's report; the proofs of (T4), (T6), Lemma T, Lemma G.",
  "- **Not read by anyone here:** T18, T20, T22, N22; N24 beyond its first statements; `quarter/one`, `quarter/three` (the facts on few elements); `kconst`, `keven`, `kwall` role texts; P3; the rest of the note (of sections 20, 35, 36, 41, 46, 47 I saw the headings only); `signs-where-it-stands.md`; any referee's report; the proofs of (T4), (T6), Lemma T, Lemma G."),
 ("The numbers of the third table's \"D counted as nothing\" line are a test, not a bound.",
  "The numbers for \"three different sums counted as nothing\" (end of §2) are a test, not a bound."),
 ("`routea.py`, `small1.py`, `table1.py`, `dbg1.py`; outputs",
  "`routea.py`, `small1.py`, `small2.py`, `small3.py`, `table1.py`, `dbg1.py`, `test_rules.py`, `test_d22.py`, and the small scripts that changed this text or a test (`fixplan*.py`, `fixtest*.py`); outputs `test_rules-2.out`, `test_d22.out`,"),
 ("11. **Joining:** β(m) < 1/√m for every even m ≥ 26. Given 1 to 10: 0.9.",
  "11. **Joining:** β(m) < 1/√m for every even m ≥ 26. Given 1 to 10: 0.9.\n\nTaken together (my guess): that statement 7 stands after two referees, 0.6; that the whole route closes every even m within three rounds of such roles, 0.3, and what it would most likely lack then is statement 8 for 40 ≤ m ≤ 100."),
]
for old, new in reps:
    assert p.count(old) == 1, old[:60]
    p = p.replace(old, new)
open('plan-below.md', 'w').write(p)
print("replacements made:", len(reps))
