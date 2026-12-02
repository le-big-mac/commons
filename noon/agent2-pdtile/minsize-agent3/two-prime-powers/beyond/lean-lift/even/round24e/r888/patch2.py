"""Role R888.  Replacements in the parts of the text after the last job (run through the wrapper, with no job running)."""
D = '/home/agent3/lean/lift-check/even/round24e/r888/'
p = open(D + 'part4.md').read()
old = "(2) The stopped run of `srchs.py` above."
new = "(2) The stopped run of `srchs.py` above. (3) `pieces888.py` grew during the sitting: the assertion of the formula S5 was added after the runs of `srchs.py`, the assertion \"S5 > 0 needs a large union\" after the run of `srchs2.py`; the runs of `built888.py`, `d11.py` and `battery.py` in this text were made again with the program as it stands, the ends of the searches were not. I added two lines to `battery.py` (the largest |S′| without a large union) while the last job was running, before the battery's turn in it; the battery's output in this text is of the program as it stands."
assert old in p; p = p.replace(old, new); open(D + 'part4.md', 'w').write(p)
s = open(D + 'part3.md').read()
old = "No assertion failed in any run of this text."
new = "No assertion failed in any run of this text. (The last two assertions were added during the sitting: the formula S5 after the runs of (4), \"S5 > 0 needs a large union\" (Remark X (X2)) after the run of (4′); the runs of (1), (2), (3) below are of the program as it stands.)"
assert old in s; s = s.replace(old, new)
old = "- *The formula S5 of `s5max.py`* (Remark X; no statement rests on it): when B lies in five classes, the number of the signings of S′ that are bad at 3^(j_0)·5^i equals the formula."
new = "- *Remark X (X2):* when B lies in five classes modulo 5^i of one class modulo 5^(i−1), the number of the signings of S′ that are bad at 3^(j_0)·5^i equals the formula S5 of `s5max.py`, and it is 0 unless a union is large at level i."
assert old in s; s = s.replace(old, new)
open(D + 'part3.md', 'w').write(s)
s = open(D + 'part3-short.md').read()
old = "|S′| ≤ 13824, and ≤ 11712 with a large union; the formula S5. **No assertion failed in any run.**"
new = "|S′| ≤ 13824, and ≤ 11712 with a large union; Remark X (X2) (the formula S5; 0 unless a union is large). **No assertion failed in any run.** (The two assertions of (X2) were added during the sitting, after the runs of items 4 and 4′; items 1 to 3 are of the program as it stands.)"
assert old in s; s = s.replace(old, new); open(D + 'part3-short.md', 'w').write(s)
print('patch2: done')
s = open(D + 'part3-short.md').read()
old = "## 3. The tests (SHORTENED here; the output lines are in `result.md`, part 3)"
new = "## 3. The tests (SHORTENED here; the output lines are whole in `result.md`, part 3; a line of output that is cut here ends with \"…\")"
assert old in s; s = s.replace(old, new); open(D + 'part3-short.md', 'w').write(s)
print('patch2: second part done')
s = open(D + 'part3-short.md').read()
old = "@@WALKTABLE@@\n"
new = old + "\nIn the walks B and F every move tried left the count equal: the second digits of 5 and of 7 of the map's multiset, and the second digits of 7 of D0, change nothing.\n"
assert old in s; s = s.replace(old, new); open(D + 'part3-short.md', 'w').write(s)
s = open(D + 'part3.md').read()
old = "(A first trial of walk D, seed 1, is kept as `walkD-try.out`"
new = "In the walks B and F every move tried left the count equal: the second digits of 5 and of 7 of the map's multiset, and the second digits of 7 of D0, change nothing. " + old
assert old in s; s = s.replace(old, new); open(D + 'part3.md', 'w').write(s)
print('patch2: third part done')
s = open(D + 'part3.md').read()
old = "and pairs with (4,4,4,4,4,2,2) at 7 and two unions (4,2^6), which has the 8 signings at 21 of the map's multiset and of D0 (asserted)). The lines of the pieces:"
new = "and pairs with (4,4,4,4,4,2,2) at 7 and two unions (4,2^6), which has 8 signings in S′, at 21, as the map's multiset and D0 have (|S′| = 8 and |N′(B)| = 2048 asserted)). The lines of the pieces:"
assert old in s; s = s.replace(old, new); open(D + 'part3.md', 'w').write(s)
print('patch2: fourth part done')
s = open(D + 'part3.md').read()
old = "the formula is asserted against exact counts in (1) to (4)):"
new = "the formula is asserted against exact counts in (1), (2), (3) and at the ends of (4′)):"
assert old in s; s = s.replace(old, new); open(D + 'part3.md', 'w').write(s)
print('patch2: fifth part done')
p = open(D + 'part2.md').read()
old = "`pieces888.py` asserts the formula against the exact count on every multiset of part 3 that lies in five classes (heavy or not)"
new = "`pieces888.py` asserts the formula against the exact count on every multiset of part 3 (1), (2), (3) and on every end of (4′) that lies in five classes (heavy or not), and in (1), (2), (3) also that the number is 0 where no union is large at level i"
assert old in p; p = p.replace(old, new); open(D + 'part2.md', 'w').write(p)
print('patch2: sixth part done')
