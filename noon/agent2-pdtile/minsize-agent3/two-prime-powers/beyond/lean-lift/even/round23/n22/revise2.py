"""N22, after the report: the tests added, parts 4 to 7 brought up to date, part 8, and the assembling program (REVEND)."""
def rep(fn, pairs):
    s = open(fn).read()
    for a, b in pairs:
        if s.count(b) == 1 and (s.count(a) == 0 or a in b): continue
        assert s.count(a) == 1, (fn, a[:70], s.count(a))
        s = s.replace(a, b)
    open(fn, 'w').write(s)
s = open('part3b.md').read()
if '(7) After the report' not in s: open('part3b.md', 'w').write(s.rstrip('\n') + '\n' + open('add_tests7.md').read().rstrip('\n') + '\n')
rep('part4.md', [
 ("of the account in `beyond-up-sets.md` the lines on twenty-two elements with the multiset of section 36).",
  "of the account in `beyond-up-sets.md` the lines on twenty-two elements with the multiset of section 36).\n- After the report: R14a's Fact E16 (`rows18/r14a/result.final.md`): its statement read in place, its proof not; it is used for the number 7128 only. T13's (B7) and (E5), T19's Lemma C18 (E5), T21's Lemma D21 (E5) and the sentence of T21's Remark 22 on 13: the lines that the credits of part 5 name, looked up by searches; not used in a proof. T23 and O23 as returned: the passages on twenty-two elements that part 0 and Remark F quote (T23's H(X), its cases (B) and (B0), its \"Lemma C22\", its number n(16); O23's Lemmas N22c and E23, its (O2), its numbers for moduli prime to 5 and to 7), read in place by searches; nothing else of them. K23 not read. The referee's report read whole; nothing of the referee's folder opened."),
 ("**that the prime 11 adds 2 at twenty-two (the two signings with twenty-two equal signs, when B is (2^11) or two full groups (1^11) at a level of 11) and that 13 can add 2 in its place (case (β))**;",
  "**that the prime 11 adds 2 at twenty-two (the two signings with twenty-two equal signs, when B is (2^11) or two full groups (1^11) at a level of 11) and that 13 can add 2 in its place (case (β))** (after the report, its changes 2 (c), (e): the two signings of (2^11) were found independently in this round by T23 and by O23, each as returned; the lead for (β) is in T21's Remark 22, \"for q = 13 a piece with one more element can have 22 − 12 + 1 = 11 elements, on which 11 can be live\", which part 5 as returned credited only for the two leads on 11; the exact value, the 2 beside 7692 + 512, the case (β) at twenty-two and Lemma A22's case list remain this text's, by the referee's reading);"),
 ("Remark R16's number 10 as stated here (T16 has finer statements for sixteen elements);",
  "(NOT mine, against what stood here as returned: Remark R16, which is R14a's Fact E16 with a cruder number: the referee's change 2 (a));"),
 ("the numbers n(12) = 35 and n(10) = 11 for the powers of 7 and for {7^b·11^a};",
  "the number n(10) = 11 for {7^b·11^a} (n(12) = 35 for the powers of 7, listed here as returned, is half of T13's (B7), \"|N_7(B)| ≤ 70\": the referee's change 2 (d));"),
 ("Remark D (its argument is T21's Remark S0 turned to the prime 5) with the counts 3848 and 4614;",
  "Remark D's wider hypothesis and its sum 3898, with the counts 3848 and 4614 (its argument is T13's (E5), as T19's Lemma C18 and T21's Lemma D21 carry it: the referee's change 2 (b); as returned I named T21's Remark S0);"),
 ("both turn out to matter in exactly one way: they are the case (α).",
  "both turn out to matter in exactly one way: they are the case (α).\n- Added after the report: **Proposition O6 is the referee's** (its offer 6); the writing out, the three fillings and the tests are mine. The sentence of Lemma N22 (e) on moduli prime to 5 is the referee's (its change 1), and so are the multisets with 7522 and 7134 and the observation that 288 and 320 are met on Z_25; the counts of them here are by my program. Remark F is mine, on the pairs of the referee's section 5. The two multisets with 836928 and 836930 are the coordinator's; the counts of them here are by my program."),
 ("1. **Lemma A22, the sum**", "0. **Proposition O6 (added after the report; the referee's argument, written out by me; read by nobody):** its proof is a count of subclasses by cases, with three steps that I filled in. A missed case would not touch 8206 or Lemma A22; it would touch \"who has 8204\" and \"the next value is 8174\". The referee's count over all structures of 11 on Z_77 and my runs of part 3 (7) support it; neither is a proof.\n1. **Lemma A22, the sum**"),
 ("and they are weak tests of this step.", "and they are weak tests of this step. Since the report: the referee asserted the clauses of Lemma A22 with a program of its own on its own runs, and its Proposition O6 gives the true numbers 450 and 422 for these two cases."),
 ("nor the four numbers of Lemma N22 (b) for the lists with a class of at least ten:", "nor the numbers 7242 and 7144 of Lemma N22 (b) (7522 and 7134 are met since the report):"),
 ("Which multisets have 8204 is not listed (under (6,4,4,4,4): |A(B)| = 512, which Lemma A22 allows for the full group (4,4,4,4,2,2,2) of 7 without (α), (β), and, by its crude sums, possibly for (10,2^6)).",
  "Which multisets have 8204: as returned this was not listed (the crude sums of Lemma A22 left (10,2^6) open); since the report Proposition O6 (iii), the referee's, lists them."),
 ("The numbers of Lemma N22 (b) for the four heavy lists with a class of at least ten are bounds, not counts.",
  "Of the numbers of Lemma N22 (b) for the four heavy lists with a class of at least ten, 7522 and 7134 are attained (since the report); 7242 and 7144 (7128 given R14a's Fact E16) are bounds, with 7234 and 7032 met by the referee."),
])
s = open('part4.md').read()
if '## 8. Changes after the referee' not in s: open('part4.md', 'w').write(s.rstrip('\n') + '\n' + open('add_part8.md').read().rstrip('\n') + '\n')
a = open('assemble.py').read()
x = "assert nsum == 1 and text.count('TIMEEND') == 1\ntext = text.replace('TIMEEND', time.strftime('%H:%M', time.gmtime()))\n"
y = "assert nsum == 1 and text.count('TIMEEND') == 0 and text.count('REVEND') == 1          # after the report: the time of the text as returned stands in part 0; REVEND is the time of this run\ntext = text.replace('REVEND', time.strftime('%H:%M', time.gmtime()))\n"
if y not in a:
    assert a.count(x) == 1; open('assemble.py', 'w').write(a.replace(x, y))
print('revise2: done')
