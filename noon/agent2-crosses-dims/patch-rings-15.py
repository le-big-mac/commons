"""patch-rings-15.py [write] : after patch-rings-14.py the broken copies stopped, as they should: one of them changes a sentence that
patch-rings-14 had reworded ("For 268 of the ways the number is not whole" is now "For 268 of the 284 ways ...").  The copy follows.
All patterns are asserted first; files are written at the end, and only with "write"."""
import sys, re
D = '/home/agent2/crosses-dims/'; files = {}
def patch(name, reps):
    s = files.get(name) or open(D + name, encoding='utf-8').read()
    for old, new in reps: assert s.count(old) == 1, '%s: not found once: %s' % (name, old[:80])
    for old, new in reps: s = s.replace(old, new)
    files[name] = s
W = open(D + 'alike/rings2-why-5-11-6-4.out', encoding='utf-8').read(); frac = re.search(r'J is not a whole number: +(\d+) patterns', W).group(1); cond = str(int(frac) + 1 + int(re.search(r'left: J is fixed: +(\d+) patterns', W).group(1)))
patch('page/broken-copies.py', [("('fewer ways fall to the count', 'For %s of the ways the number is not whole', 'For %d of the ways the number is not whole')," % (frac, int(frac) - 10),
                                 "('fewer ways fall to the count', 'For %s of the %s ways the number is not whole', 'For %d of the %s ways the number is not whole')," % (frac, cond, int(frac) - 10, cond))])
patch('publish-crosses.py', [("'patch-rings-14.py',", "'patch-rings-14.py', 'patch-rings-15.py',")])
for name, s in files.items(): print('%-28s patterns found; %d characters' % (name, len(s)))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for name, s in files.items(): open(D + name, 'w', encoding='utf-8').write(s)
    print('written')
