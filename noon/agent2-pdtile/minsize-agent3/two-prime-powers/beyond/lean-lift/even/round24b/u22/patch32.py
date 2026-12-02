miss = []
def rep(fn, old, new, cnt=1):
    s = open(fn).read()
    if s.count(old) != cnt: miss.append((fn, old[:60], s.count(old))); return
    open(fn, 'w').write(s.replace(old, new))
rep('summ.py', "    if fn.startswith('recount'): continue\n", "    if fn.startswith('recount') or fn.startswith('three22'): continue\n")
rep('checknums.py', "    if fn.startswith('recount'): continue\n", "    if fn.startswith('recount') or fn.startswith('three22'): continue\n")
rep('part3.tmpl.md', "`climb`: from a multiset of one of the families,", "`x14` (fifth version, after the reports): (14,2,2,2,2) with the class of fourteen as (10,1^4) at level 2 of 5, its ten with a single element as (1^11) at 11, and 13 and 7 placed for the third kind of Statement 7 (one subclass of six, two of three and ten single elements at 13); the classes of two take their parts at random, and in about a third of the multisets one residue is changed. `climb`: from a multiset of one of the families,")
s = open('checknums.py').read()
s += '''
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
    for m in re.findall(r'four lists: largest \\|Exc\\| met under \\(14, 2, 2, 2, 2\\): (\\d+)', t): mx14 = max(mx14, int(m))
    for m in re.findall(r'four lists: largest \\|Exc\\| met under \\(12, 4, 2, 2, 2\\): (\\d+)', t): mx12 = max(mx12, int(m))
assert mx14 == 8 and mx12 == 2, (mx14, mx12)
print('checknums, after the reports: the quoted numbers of the fifth version stand in the files; the largest |Exc| met under (14,2,2,2,2) is %d, under (12,4,2,2,2) %d' % (mx14, mx12))
'''
open('checknums.py', 'w').write(s)
print('MISSES:', miss)
