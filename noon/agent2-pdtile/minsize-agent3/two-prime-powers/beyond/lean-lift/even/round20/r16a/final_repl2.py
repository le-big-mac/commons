"""R16a, third sitting: one more replacement after final_repl.py (the short form of Remark X in part 0 follows its statement), and the time of the end of the sitting.  usage: final_repl2.py "END TIME" """
import sys
s = open('result.md').read()
def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:70]); s = s.replace(old, new)
rep("and for eighteen there are exactly the two pairs (55, 91) and (65, 77). Not covered: prime powers and divisors with three primes.",
    "and for eighteen there are exactly the two pairs (55, 91) and (65, 77). Not covered: prime powers; divisors with three primes; two divisors with a common prime; odd numbers of elements above sixteen (seventeen equal signs can be bad at 17 and at 35). (The last two added after the second looks, with the statement.)")
rep("the heading and the first paragraph of this part; each with what it said at the second looks.\n- *Numbers:*",
    "the heading and the first paragraph of this part; each with what it said at the second looks. And the short form of Remark X in part 0 now names the two further things not covered that its statement names since the offered replacements.\n- *Numbers:*")
rep("- **End of the third sitting** (by command): 10:26 UTC on 30 November 2026;", "- **End of the third sitting** (by command): " + sys.argv[1] + ";")
open('result.md', 'w').write(s)
print('three stretches replaced')
