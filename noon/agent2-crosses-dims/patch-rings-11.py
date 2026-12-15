"""patch-rings-11.py [write] : after patch-rings-9.py the page's test failed in one place, as it should: a second check, further on in the
same assertion, still asked that the first open size be 55 (beside the check that 29 and 31 are primes).  It now asks for 98 there too.
All patterns are asserted first; the file is written at the end, and only with "write"."""
import sys
D = '/home/agent2/crosses-dims/'; files = {}
def patch(name, reps):
    s = files.get(name) or open(D + name, encoding='utf-8').read()
    for old, new in reps: assert s.count(old) == 1, '%s: not found once: %s' % (name, old[:80])
    for old, new in reps: s = s.replace(old, new)
    files[name] = s
patch('page/shot-crosses.js', [("&& [29, 31].every(q => [2, 3, 5].every(d => q % d !== 0)) && Number(N.NEXT1) === 55 && ", "&& [29, 31].every(q => [2, 3, 5].every(d => q % d !== 0)) && Number(N.NEXT1) === 98 && ")])
patch('publish-crosses.py', [("'patch-rings-9.py', 'patch-rings-10.py',", "'patch-rings-9.py', 'patch-rings-10.py', 'patch-rings-11.py',")])
for name, s in files.items(): print('%-28s patterns found; %d characters' % (name, len(s)))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for name, s in files.items(): open(D + name, 'w', encoding='utf-8').write(s)
    print('written')
