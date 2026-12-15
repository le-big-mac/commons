"""patch-rings-26.py [write] : the list of what is copied gets the two small patches that followed the first whole finishing run on the
102-point change (patch-rings-25.py and this one).  The pattern is asserted first; the file is written at the end, and only with "write"."""
import sys
D = '/home/agent2/crosses-dims/'; name = 'publish-crosses.py'; s = open(D + name, encoding='utf-8').read()
old = "LIST += ['patch-rings-24.py']\n"; assert s.count(old) == 1
s = s.replace(old, "LIST += ['patch-rings-24.py', 'patch-rings-25.py', 'patch-rings-26.py']\n"); compile(s, name, 'exec'); print('%s: the pattern found' % name)
if len(sys.argv) > 1 and sys.argv[1] == 'write': open(D + name, 'w', encoding='utf-8').write(s); print('written')
