"""one-off edit of rev/s_part8.md: change 1 of referee z20a was made with one name otherwise; a paragraph on what each row rests on."""
p = 'rev/s_part8.md'; s = open(p, encoding='utf-8').read()
old = "1 (Lemma B, the 336 at its source): made as asked: \"Given\" and proof name T16's Statement 66⁺, Lemma T and W18's Lemma 2 (a) (which is (8.4) for four elements at every divisor); I checked the three lines against T16's statement and its table row."
new = "1 (Lemma B, the 336 at its source): made, with one name otherwise: \"Given\" and proof name T16's Statement 66⁺, Lemma T and, where the report has (8.4), W18's Lemma 2 (a) (four elements bad at d have sum 0 for every d; (8.4) is about divisors prime to 3, and d is divisible by 3 here); I checked the three lines against T16's statement and its table row."
assert s.count(old) == 1; s = s.replace(old, new)
old = "**Statements added, with whose each is.**"
new = ("**The rows now, and what each rests on beyond the text as returned.** Theorem 6 (a), under (H): (8,6,6) 31850 and (16,2,2) 31816: nothing new. (12,4,4) 31686 and (10,6,4) 31664: Proposition 4⁺ (31710 and 31688 without it). (8,8,4) 31216, attained: Proposition 4⁺ (31240 without it). (14,4,2) 31080: W18's Lemma 3 for the column III (referee z20b's change 7) and Proposition 4⁺ (31104 without the proposition; 31488 and 31512 with T20's column). (12,6,2) 31270 and (10,8,2) 30600: unchanged. Theorem 7, every C: (16,2,2) 32872: unchanged. (10,6,4) 32346: R1064's Lemma B (3), with Lemma C. (12,4,4) 32298: R1244's Lemma W16 (2). (8,6,6) 32244: unchanged, given T14's Remark N14′. (8,8,4) 32144: R884's Lemma G884 (i), with T20's Lemma P88′. (12,6,2) 31848, (14,4,2) 31800, (10,8,2) 31600: unchanged. The sums are asserted by `rows_after.py`.\n\n"
       + old)
assert s.count(old) == 1; s = s.replace(old, new)
open(p, 'w', encoding='utf-8').write(s); print('patched')
