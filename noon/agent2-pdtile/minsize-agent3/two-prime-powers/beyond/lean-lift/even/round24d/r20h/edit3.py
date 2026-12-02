"""R20h, last replacements: one-off edits of tabjoin.py (the table of Statement 11 gives "below 501954" for both
columns of numbers: referee r20hb's second report, change 3) and of summ2.py (the row u22 of part 3 says what ran,
computed from the output file: its change 1).  The copies as at the second look are *.at-second-look.py."""
t = open('tabjoin.py').read()
a = "| with X′ and the 31778 of Z20b\\'s Statement 10 | in the placement | below 501954 |', '|---|---|---|---|---|---|']"
b = "| below 501954 | with X′ and the 31778 of Z20b\\'s Statement 10 | in the placement | below 501954 |', '|---|---|---|---|---|---|---|']"
assert t.count(a) == 1; t = t.replace(a, b)
a = "    tj.append('| %s | %d | %s | %d | %s | %d |' % (name(l), b0[0], b0[1], b1[0], b1[1], TARGET - b1[0]))"
b = "    tj.append('| %s | %d | %s | %d | %d | %s | %d |' % (name(l), b0[0], b0[1], TARGET - b0[0], b1[0], b1[1], TARGET - b1[0]))"
assert t.count(a) == 1; t = t.replace(a, b)
a = "assert TARGET - 501624 == 330 and T + 4 * 32626 + 7264 + 29056 == 502744"
b = a + "\nassert [TARGET - J0[l] for l in ((10,4,4,4,2), (12,4,4,2,2), (10,6,4,2,2), (14,4,2,2,2))] == [1544, 856, 1300, 1906]       # referee r20hb's second report, change 3"
assert t.count(a) == 1; t = t.replace(a, b)
open('tabjoin.py', 'w').write(t)
s = open('summ2.py').read()
a = "        ('u22', 'U22\\'s named A (a class of ten, Exc(A) ≠ ∅ with minimal divisors 25 and 119) with every two elements of one class modulo 5 as P, on Z_8925'),"
assert s.count(a) == 1
b = "        ('u22', U22WHAT),"
s = s.replace(a, b)
a = "FAMS = ["
pre = '''# the family u22 as it ran (referee r20hb's second report, change 1): the pairs that the run reached, from its output file
_A = [int(x) for x in re.search(r'A = \\[([0-9, ]+)\\] on Z_2975', [x for x in open('/home/agent3/lean/lift-check/even/round24b/u22/named-100.out') if x.startswith('kind 17 at the second level of 5')][0]).group(1).split(',')]
_all = [(x, y) for x in range(22) for y in range(x + 1, 22) if _A[x] % 5 == _A[y] % 5]
_done = sorted(set((int(m.group(1)), int(m.group(2))) for m in re.finditer(r'P = elements (\\d+), (\\d+) of U22', open('post-u22.out').read())))
_size = lambda x: sum(1 for v in _A if v % 5 == _A[x] % 5)
_two = [p for p in _all if _size(p[0]) == 2]; _four = [p for p in _all if _size(p[0]) == 4]
assert _done == _all[:len(_done)] and (len(_done), len(_all), len(_two), len(_four)) == (40, 59, 2, 12)
assert sum(1 for p in _done if p in _two) == 1 and sum(1 for p in _done if p in _four) == 0
U22WHAT = ('U22\\'s named A (a class of ten, Exc(A) ≠ ∅ with minimal divisors 25 and 119) on Z_8925, with the first %d of its %d pairs of two elements of one class modulo 5 as P '
           '(the run stopped at its limit of 150 seconds; one of the two classes of two and no pair inside a class of four was reached)' % (len(_done), len(_all)))
'''
assert s.count(a) == 1; s = s.replace(a, pre + a)
open('summ2.py', 'w').write(s)
print('edited')
