"""asserts that the numbers which the prose of the text quotes from the named multisets stand in named-4.out, and a few numbers of the runs"""
import re, glob
s = open('named-4.out').read()
def line(tag):
    m = [l for l in s.splitlines() if l.startswith(tag)]; assert len(m) == 1, (tag, len(m)); return m[0]
def has(tag, *subs):
    l = line(tag)
    for x in subs: assert x in l, (tag, x)
for lst in ['(6, 4, 4, 4, 4)', '(6, 6, 4, 4, 2)', '(8, 4, 4, 4, 2)', '(6, 6, 6, 2, 2)', '(8, 6, 4, 2, 2)', '(10, 4, 4, 2, 2)', '(12, 4, 2, 2, 2)', '(10, 6, 2, 2, 2)', '(8, 8, 2, 2, 2)', '(14, 2, 2, 2, 2)']:
    has('kind 17 beside five equal sums, list %s, Z_595' % lst, "|Exc| = 2,")
has('kind 17 beside five equal sums, list (6, 6, 4, 4, 2), Z_595', "|N'| = 7200, |Exc| = 2,")
has('kind 17, (6,6,4,4,2), T in the two classes of six, Z_595', "|N'| = 7202, |Exc| = 0,")
has('kinds 13 and 17, (6,4,4,4,4), Z_7735', "|N'| = 7704, |Exc| = 10, |A(A)| = 22,")
has('kind 13, (6,4,4,4,4), Z_455', "|Exc| = 8,")
has("N22's structures, list (6, 6, 4, 4, 2), Z_385", "|N'| = 7714, |Exc| = 0, |A(A)| = 514,")
has("N22's structures, list (6, 4, 4, 4, 4), Z_385", "|N'| = 8206, |Exc| = 0, |A(A)| = 514,")
has('minimal divisors 7 and 95 (kind 19), Z_665', "|Exc| = 2,")
has('minimal divisors 11 and 85 (twenty-two equal signs), Z_935', "|Exc| = 2,")
has("U20's twenty elements with |Exc| = 12, and the element 0 twice, Z_5005", "|Exc| = 24,")
has("U20's twenty elements with |Exc| = 12, and its element 3430 twice more, Z_5005", "|N'| = 300, |Exc| = 40,")
has("U20's (4,4,4,4,4) with |Exc| = 2, and its element 1001 twice more, Z_5005", "|Exc| = 6,", "list at 5: (6, 4, 4, 4, 4)")
has('minimal divisors 175 and 143 under (10,4,4,2,2), Z_25025', "|Exc| = 2,", "list at 5: (10, 4, 4, 2, 2)")
# the runs: no signing with three minimal divisors; the largest |Exc| of all runs is 40; 8 signings of kind 13 with |sum| 20 are met; all finished
mx = 0; mm = 0; m8 = 0; kinds = set()
for fn in glob.glob('*.out'):
    if fn.startswith('recount') or fn.startswith('three22'): continue
    t = open(fn).read()
    if fn.startswith('o15'): assert 'no assertion failed' in t; continue
    assert 'no assertion failed' in t, fn
    mx = max(mx, int(re.search(r'the largest \|Exc\|: (\d+)', t).group(1)))
    mm = max(mm, int(re.search(r'largest number of minimal divisors of a signing: (\d+)', t).group(1)))
    r = re.search(r'largest number of signings of kind 13 with \|sum\| 20 in one multiset: (\d+)', t)
    if r: m8 = max(m8, int(r.group(1)))
    kinds |= set(re.findall(r"^    (\(\(.*?\), \d+\)): \d+   e\.g\.", t, re.M))
assert mx == 40 and mm == 2 and m8 == 8, (mx, mm, m8)
want = {'(((5,), (7, 17)), 10)', '(((5,), (7, 13)), 20)', '(((5, 7), (11, 13)), 2)', '(((5, 11), (7, 13)), 6)', '(((5, 13), (7, 11)), 18)', '(((5, 19), (7,)), 14)', '(((5, 17), (11,)), 22)'}
assert kinds == want, (sorted(kinds - want), sorted(want - kinds))
# the pair 175, 143 under (12,4,2,2,2): the family twelve
tw = ''.join(open(fn).read() for fn in glob.glob('twelve-*.out'))
assert '(((5, 7), (11, 13)), 2)' in tw and 'minimal divisors [143, 175]' in tw
r = re.findall(r'four lists: largest \|Exc\| met under \(12, 4, 2, 2, 2\): (\d+)', tw); assert r and max(map(int, r)) == 2, r
print('checknums: every quoted number stands in the output files; the largest |Exc| of all runs is %d; the largest number of minimal divisors is %d; the kinds of pairs met are the seven of the text' % (mx, mm))
# the pair 175, 143 under both lists with a class of ten: the family ten has no signing of kind 17, and |Exc| = 2 occurs under each list
for fn in glob.glob('ten-*.out'):
    t = open(fn).read()
    assert 'S3I: of them with a second minimal divisor (kind 17: |sum| 10): 0' in t and 'four lists: largest |Exc| met under (10, 4, 4, 2, 2): 2' in t and 'four lists: largest |Exc| met under (10, 6, 2, 2, 2): 2' in t, fn
print('checknums: the family ten has |Exc| = 2 under (10,4,4,2,2) and under (10,6,2,2,2), all of it outside P5')

# after the reports: the lines of the fifth version that the prose quotes
s5 = open('named-100.out').read()
def has5(tag, *subs):
    m = [l for l in s5.splitlines() if l.startswith(tag)]; assert len(m) == 1, (tag, len(m))
    for x in subs: assert x in m[0], (tag, x)
has5('referee u22b: (14,2,2,2,2) with |Exc| = 8, Z_25025', "|N'| = 6118, |Exc| = 8,")
has5('referee u22b: (14,2,2,2,2) with the kinds 17 and 13 11 together, Z_425425', "|N'| = 6396, |Exc| = 4,")
for w in ('sum 6', 'sum 14', 'sum 4'): has5('referee u22a: a least divisor of three primes, %s, Z_385' % w, "|N'| = 6008, |Exc| = 0,")
has5("N22's referee: (10,4,4,2,2) with 7522, Z_1925", "|N'| = 7522, |Exc| = 0, |A(A)| = 514,")
has5("N22's referee: (10,6,2,2,2) with 7134, Z_1925", "|N'| = 7134, |Exc| = 0, |A(A)| = 514,")
has5('kind 17 at the second level of 5: minimal divisors 25 and 119 under (10,4,4,2,2), Z_2975', "|N'| = 6848, |Exc| = 2,")
has5('(14,2,2,2,2) with minimal divisors 275 and 91, my own building, Z_25025', "|N'| = 6042, |Exc| = 4,")
assert '(14,2,2,2,2): multisets with the kinds 17 and 13 11 together: 1' in s5 and "(14,2,2,2,2): signings bad at no power of 5 with a minimal divisor of primes (5, 7, 11): 6" in s5
t3 = open('three22.out').read(); assert 'not at 5: 16' in t3 and 'bad exactly at [15, 77]' in t3 and 'sum 4;' in t3
mx14 = 0; mx12 = 0
for fn in glob.glob('*.out'):
    t = open(fn).read()
    for m in re.findall(r'four lists: largest \|Exc\| met under \(14, 2, 2, 2, 2\): (\d+)', t): mx14 = max(mx14, int(m))
    for m in re.findall(r'four lists: largest \|Exc\| met under \(12, 4, 2, 2, 2\): (\d+)', t): mx12 = max(mx12, int(m))
assert mx14 == 8 and mx12 == 2, (mx14, mx12)
print('checknums, after the reports: the quoted numbers of the fifth version stand in the files; the largest |Exc| met under (14,2,2,2,2) is %d, under (12,4,2,2,2) %d' % (mx14, mx12))
