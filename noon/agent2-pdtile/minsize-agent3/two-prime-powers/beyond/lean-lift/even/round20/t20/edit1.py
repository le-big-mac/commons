p = 'part1.md'; s = open(p).read()
i = s.index("In the brief's multiset the four pieces are 22880, 544, 8832 and 2178"); j = s.index("The rows (12,4,4) and (8,8,4) are 438 and 416 above")
new = "In the brief's multiset the four pieces are 22880, 544, 8832 and 2178 (sum 34434; part 3): E and N′ are at their bounds, the rest of II is at half of its bound and III at 8832 of 9392. By the brief its class of sixteen has 15078 bad signings where a best sixteen has 15218, so III is larger in other multisets (at most 4·2348 = 9392). The four single bounds add up to 1104 more than 34434, so, as for (14,2,2) at eighteen, the row can close only by a bound for S′, III and N′ taken together (a trade); none is proved here. "
s = s[:i] + new + s[j:]; open(p, 'w').write(s)
p = 'part3.md'; s = open(p).read()
old = "**All five numbers are probed from far below only**; these tests would catch a gross error and say nothing about how sharp the lemmas are."
new = """For (17,3) these random classes met no signing of III at all (largest count 0): that run tests nothing. `test_l1715.py` BUILDS the multisets of twenty for the two rows with two classes (the 3-adic digits from a random tree of splits, the class of three as (1,1,1), the class of five as (3,1,1) or (3,2); III \\\\ F_0 counted over all 2^20 signings; ASSERTED: at most the lemma's number):

@@OUT:test_l1715-l173.out:260@@
@@OUT:test_l1715-l155.out:260@@

**All five numbers are probed from below only**, most of them from far below (for (17,3) the largest value met stands in the line above; it comes from a class of seventeen with 3-split (15,1,1) at the level of the class of three, whose case bound is 21978, against the lemma's 30688); these tests would catch a gross error and say nothing about how sharp the lemmas are. The rows (17,3) and (15,5) are asserted again, as rows, in `test_rows20.py`."""
assert old in s; s = s.replace(old, new.replace('\\\\\\\\', '\\\\')); open(p, 'w').write(s)
p = 'part7.md'; s = open(p).read()
old = "the brief allows three. "
new = "the brief allows three; and once more for twelve seconds (a trial of `test_l1715.py`). "
assert old in s; open(p, 'w').write(s.replace(old, new)); print('edited three parts')
