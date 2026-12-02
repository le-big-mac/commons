FILES = {}
cur = None
def load(f):
    global cur
    cur = f
    if f not in FILES: FILES[f] = open(f).read()
def rep(a, b, cnt=1):
    assert FILES[cur].count(a) == cnt, (cur, a[:80], FILES[cur].count(a)); FILES[cur] = FILES[cur].replace(a, b)
load('part3.md')
rep("```\n@@INCLUDE second17438.out@@\n```\n", """```
@@INCLUDE second17438.out@@
```

And the four numbers that Statements 3 (f) and 6 (c) call attained (`built4.py`, output `built4.out`): on Z_1925, one built multiset each with (6,4,4,4,4), (6,6,4,4,2), (8,4,4,4,2) and a class of two outside, and with (4,4,4,2,2) and a class of eight outside, at the second level of 5, all with (4,4,4,4,4,2,2) at 7 and (4,2^10) at 11; the program ASSERTS |A(B)| = 2056 and |N′(B)| = 17440, 16456, 16392, 11016, and every clause of (2):

```
@@INCLUDE built4.out@@
```
""")
rep("**(3) The second value** (`second17438.py`", "**(3) Built values: the second value, and four numbers that are attained.** The second value (`second17438.py`")
load('part2.md')
rep("(N24's referee n24b met 11016 in a search; my runs: part 3.) ∎", "(N24's referee n24b met 11016 in a search; counted here on a built multiset: part 3 (3).) ∎")
load('part5.md')
rep("- The programs `tabh24.py`, `h24lib.py`, `testh24.py`, `second17438.py`, `summary.py` are mine;", "- The programs `tabh24.py`, `h24lib.py`, `testh24.py`, `second17438.py`, `built4.py`, `summary.py` are mine;")
for f, t in FILES.items(): open(f, 'w').write(t)
print('text edits 15 made in %d files' % len(FILES))
