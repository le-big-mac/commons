s = open('part3.md').read()
def rep(a, b, cnt=1):
    global s
    assert s.count(a) == cnt, (a[:80], s.count(a)); s = s.replace(a, b)
rep("The runs (each line is the program's own):\n\n```\n@@RUNS@@\n```\n",
    """The runs with the programs as they stand (each line is the program's own; "the largest |N'| - Tool 1" is |N′(B)| − P(S) in case C):

```
@@RUNS@@
```
""")
rep("**(4) What the tests do not reach.**", """**(4) Earlier runs, with the programs as they stood then** (kept as they came; before Statement 4b was written, and before the moduli with 49 and 13; what they asserted is a subset of what the runs of (2) assert: the clause on the structure with 16588 for 16456 and 16252; in `test-C91-875.out` case C still held the two structures of case C5, 91 structures, with P(S) + 14572 as their only bound; `test-C-875.out` and `test-c5-175.out` have case C5 and its assertions). They are not counted in the summary above:

```
@@INCLUDE test-exc-175.out@@
@@INCLUDE test-M-875.out@@
@@INCLUDE test-top-1925.out@@
@@INCLUDE test-Eplus-875.out@@
@@INCLUDE test-C91-875.out@@
@@INCLUDE test-c5-175.out@@
@@INCLUDE test-C-875.out@@
```

**(5) What the tests do not reach.**""")
rep("The moduli have the primes 5, 7 and 11 only, 7 to the first power (N24's numbers for 13, 17, 19 and for the second level of 7 are taken, not tested here), and at most three levels of 5.",
    "The moduli have the primes 5, 7, 11 and, in a few runs, 13 or the square of 7 (N24's numbers for 13, 17, 19 and for the second level of 7 are taken; nothing here is aimed at them), and at most three levels of 5.")
open('part3.md', 'w').write(s)
print('text edits 5 made')
