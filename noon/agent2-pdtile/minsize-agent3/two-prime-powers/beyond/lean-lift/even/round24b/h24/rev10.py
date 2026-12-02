"""H24, after the reports: three sums asserted in the table; one more built multiset in after1.py (the 1024 of Statement 3 (e'));
the words of parts 3 and 7 that name them (nothing is written unless every replacement applies)."""
FILES = {}
cur = None
def load(f):
    global cur
    cur = f
    if f not in FILES: FILES[f] = open(f).read()
def rep(a, b, cnt=1):
    assert FILES[cur].count(a) == cnt, (cur, a[:90], FILES[cur].count(a)); FILES[cur] = FILES[cur].replace(a, b)
load('tabh24.py')
rep("# ---- after the reports ----\n", "# ---- after the reports ----\nassert 2016 + 1204 + 2056 == 5276 and 2016 + 14572 == 16588 and 2 * comb(6, 4) * 4 ** 4 == 7680      # sums that the text names\n")
load('after1.py')
rep("print('%d multisets counted; every expected value asserted' % COUNT[0])\n", '''# mine: (2,2,2,2,2) at the second level of 5 with a class of fourteen outside, which is one full group (4,4,2,2,2) at the third level:
# the 1024 = 32 * 2^5 of Statement 3 (e') at the higher level, on Z_125
B = [5 * d for d in range(5) for _ in range(2)] + [1 + 25 * d for d, size in enumerate([4, 4, 2, 2, 2]) for _ in range(size)]
o = show("mine: (2,2,2,2,2) with a class of fourteen, the 1024 of Statement 3 (e')", B, 125, None, case='E+', high=1024)
print('   the number of signings outside F_0 at divisors with a higher exponent of 5: %d' % o['high'])
print('%d multisets counted; every expected value asserted' % COUNT[0])
''')
load('part3.md')
rep("and two of mine: ((6,4,4,4,4); 2) on Z_25, with 15384, and a multiset of case C without a live level below i on Z_9625, with 3736:",
    "and three of mine: ((6,4,4,4,4); 2) on Z_25, with 15384; a multiset of case C without a live level below i on Z_9625, with 3736; and (2,2,2,2,2) with a class of fourteen on Z_125, the class of fourteen being one full group (4,4,2,2,2) at the next level, with 1024 signings at the higher level (the number of Statement 3 (e′), asserted):")
rep("the multisets that the two reports name and two of mine,", "the multisets that the two reports name and three of mine,")
load('part7.md')
rep("`rev1.py` to `rev9.py` are the edits of the programs and of the parts,", "`rev1.py` to `rev10.py` are the edits of the programs and of the parts,")
load('part8.md')
rep("`rev9.py` added the family `clow` to `testh24.py`;", "`rev9.py` added the family `clow` to `testh24.py`; `rev10.py` added three sums to the table's assertions and one more built multiset to `after1.py`;")
for f, t in FILES.items(): open(f, 'w').write(t)
print('rev10 made in %d files' % len(FILES))
