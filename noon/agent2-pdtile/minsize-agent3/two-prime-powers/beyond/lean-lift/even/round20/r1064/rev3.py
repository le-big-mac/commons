def rep(f, old, new):
    s = open(f).read(); assert s.count(old) == 1, (f, old[:70], s.count(old)); open(f, 'w').write(s.replace(old, new))
rep('part3c.tpl', "588 and 724 (Lemma B⁺) from below only: with N_5(A) = ∅ the largest W⁺ of my runs is 424, the second referee's 462.",
    "588 and 724 (Lemma B⁺) from below only: in my runs with structures of 7 (kind `n7`) the largest W⁺ is 424; the second referee has 462 with N_5(A) = ∅, by its count.")
rep('part0.md', "not every constant is met: 4944, 4896, 4704, 824, 816-by-case, 784, 760, 146, 5256, 136 and the weights are met; 4968, 828, 602 (588), 738, 708, 2076 and seven case numbers of Lemma A's case (C2b) are probed from below only.",
    "not every constant is met. Met: 4944, 4896 (= 6·816), 4704 (= 6·784), 4560, 146 and 5256, 136, 2178, and the weights 480, 492, 512, 552, 520. Probed from below only: 4968 and 828, 602 (588), 738, 708, 2076, the 8 of Remark C8, and seven case numbers of Lemma A's case (C2b).")
rep('part7.md', "If 2388 = 484 + 1904 (under (10,4,2,2,2)) is the largest value of |S′ ∪ N′(B)|, the row's number is 33972.",
    "If 2388 = 484 + 1904 (under (10,4,2,2,2)) is the largest value of |S′ ∪ N′(B)|, the row's number is 33972. (After the reports: Remark S has the second referee's evidence for that, and statement 17 what is proved with more given: down to 34304.)")
rep('part7.md', "- **Slips of process.**", "- **After the reports:** what I changed, what I could not do and the slips of the revision are in part 8.\n- **Slips of process** (of the first sitting).")
print('rev3: replacements made')
