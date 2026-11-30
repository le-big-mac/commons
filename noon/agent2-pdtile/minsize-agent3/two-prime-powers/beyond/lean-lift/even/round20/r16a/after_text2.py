def rep(fn, pairs):
    s = open(fn).read()
    for old, new in pairs:
        assert s.count(old) == 1, (fn, old[:70], s.count(old))
        s = s.replace(old, new)
    open(fn, 'w').write(s)
rep('r7.md', [
 ("- **Not done:** Hypothesis H (a bound for N′ of twenty elements outside the five lists of H20; no Lemma N20); so the row is NOT closed by this text.",
  "- **Not done:** Hypothesis H (a bound for N′ of twenty elements outside the five lists of H20; no Lemma N20); so the row is NOT closed by this text. (After the reports: it is closed given the table text's Lemma N20 (b), (c) as returned: Corollary R20-T.)"),
 ("Whether |S| ≤ min(|N′(A)|, |N′(A′)|) holds for every multiset of the row (η is not injective, but in B_X the inequality still holds).",
  "(Changed after the second referee's report, its change 2: as returned \"Whether |S| ≤ min(|N′(A)|, |N′(A′)|) holds for every multiset of the row (η is not injective, but in B_X the inequality still holds)\".) |S| ≤ min(|N′(A)|, |N′(A′)|) does NOT hold for every multiset of the row: the second referee's B_Y has 26 against 24 (Lemma I20 (c))."),
 ("both are still asserted in `rows1622.py` as \"(2)\" and have not failed on any multiset that the row test or the family test built (B_X is counted without the assertions);",
  "both are still asserted in `rows1622.py` as \"(2)\" and have not failed on any multiset that the row test or the family test built (B_X and, after the reports, B_Y are counted without the assertions; on B_Y both fail, as they must);"),
])
open('r7.md', 'a').write("""- **After the reports (the second sitting).** *Not done:* a program of my own for the first referee's exhaustive list on two-prime moduli (its 5.4), so that statement is not taken; a test of Remark W20‴ on multisets other than the brief's and the family of the record (no built multiset of the row runs had X_W = 2208 with the 3-split (6,6,4)); T20 and R16b were read in their statements only and not refereed (I was told not to). *The referees' programs:* none opened. *The brief's sentence* "each class of six is (2, 2, 2) modulo 27" is wrong for the multiset it describes (the second referee's E5; the author of the brief says the slip is its own); this text had not used it. *Slips of this sitting:* the programs `rows1622.py`, `rowtest.py`, `fam20.py`, `u18.py`, `v18.py`, `tables20.py` were edited (`after_patch.py`, and two stream edits of `rows1622.py` and `tables20.py` while two runs were going, which kept the form they had started with: the runs `rowtest-usual-6` and `rowtest-lev2-7` do not have the assertion of Remark W20′ (iii), the later run of `fam20.py` has it); the forms as returned are kept as `*.as-returned.py`. Every Python run went through `cap2g.sh`; at most two Python processes of mine ran at a time in this sitting (by the order of my commands; the stream edits are not Python).
""")
print('part 7 brought up to date')
rep('r1.md', [
 ("with classes of sizes (4,4,4,3,3) modulo 5^i. Then |N′(A)| ≤ 34.", "with classes of sizes (4,4,4,3,3) modulo 5^i. Then |N′(A)| ≤ 34. (After the reports: 32, Remark V18′.)"),
 ("(c) So **4·s_C + |S| ≤ 544**.", "(c) So **4·s_C + |S| ≤ 544**. (After the reports: 32 and 64 for the 64 and 68 of (b): Remark H20′.)"),
])
import shutil
shutil.copyfile('r0.md', 'r0.as-returned.md'); shutil.copyfile('r6.md', 'r6.as-returned.md')
shutil.copyfile('r0.new.md', 'r0.md'); shutil.copyfile('r6.new.md', 'r6.md')
print('parts 0 and 6 replaced; pointers set in part 1')
