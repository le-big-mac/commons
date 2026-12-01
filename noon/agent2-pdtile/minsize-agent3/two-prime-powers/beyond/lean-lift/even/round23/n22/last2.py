"""N22: one bullet of the last list brought up to date with my own count of the multiset of O23's Remark R7."""
s = open('part4.md').read()
a = "the counts are O23's and my referee's, not mine): **taken word for word**. My own tests still do not meet 1458 (part 3 (6), part 6)."
b = "the counts named in the sentence are O23's and my referee's): **taken word for word**. Counted since with my counter too (`craft22e.py`, asserted: 1458 signings outside sum 0, all bad first at 35; read by nobody). The sentences of part 3 (6) and of part 6 that say that no test of mine meets 1458 were written before this count and stand as they were."
assert s.count(a) == 1; open('part4.md', 'w').write(s.replace(a, b)); print('last2: done')
