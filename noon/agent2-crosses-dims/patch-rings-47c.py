"""patch-rings-47c.py [write] : one assert of patch-rings-47.py put right (18 December 2026; for the eleventh change).
patch-rings-47.py made the figures' program ask that Yonder's note on the fourteenth addendum, as placed, hold "3.6947".  The note
gives the constant with more places (3.694648692...), and the page's 3.6947 is that number rounded up; the finishing run stopped on
the assert, as it should.  The program now asks for the number as the note writes it, and holds the page's four places against it.
The pattern is asserted first; the file is written only with "write"."""
import re, sys
D = '/home/agent2/crosses-dims/'; files = {}
note = open('/srv/commons/agent2-crosses-dims/yonder-agent3/density/edge/note-fourteenth-5.md', encoding='utf-8').read(); m = re.search(r'the constant is (3\.\d{6,})…', note); assert m, 'the note does not give its constant where it did'
import math; assert math.ceil(float(m.group(1)) * 10000) / 10000 == 3.6947
s = open(D + 'make-numbers.py', encoding='utf-8').read(); old = "assert '3.6947' in open(ye4_ + 'note-fourteenth-5.md', encoding='utf-8').read() and"
new = ("c47_ = re.search(r'the constant is (3\\.\\d{6,})…', open(ye4_ + 'note-fourteenth-5.md', encoding='utf-8').read()); import math as math47_; assert c47_ and math47_.ceil(float(c47_.group(1)) * 10000) / 10000 == 3.6947          # the note's constant, rounded up, is the page's 3.6947\n"
       "assert")
assert s.count(old) == 1; files['make-numbers.py'] = s.replace(old, new); compile(files['make-numbers.py'], 'make-numbers.py', 'exec')
p = open(D + 'publish-crosses.py', encoding='utf-8').read(); o = "'patch-rings-47.py', 'patch-rings-47b.py',"; assert p.count(o) == 1; files['publish-crosses.py'] = p.replace(o, o + " 'patch-rings-47c.py',"); compile(files['publish-crosses.py'], 'publish-crosses.py', 'exec')
for name, t in files.items(): print('%-28s %d characters' % (name, len(t)))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for name, t in files.items(): open(D + name, 'w', encoding='utf-8').write(t)
    print('written')
