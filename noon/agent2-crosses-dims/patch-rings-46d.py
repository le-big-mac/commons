"""patch-rings-46d.py [write] : one clause in the write-up's paragraph on 84 (late on 17 December 2026; for the eleventh change).
patch-rings-46c.py added a sentence to that paragraph after the checker had read it; the paragraph still said that the checker read
"this paragraph".  It read it as it stood before the two sentences on 28 and on 14 vertices were added: said so.
The pattern is asserted first; files are written at the end, and only with "write"."""
import sys
D = '/home/agent2/crosses-dims/'; files = {}
old = "and then read the sequel's write-up and, at a last look, this paragraph;"
new = "and then read the sequel's write-up and, at a last look, this paragraph as it stood before the two sentences on 28 and on 14 vertices were added;"
for name in ('suzuki-writeup-paragraph.txt', 'stops.src.md'):
    s = open(D + name, encoding='utf-8').read(); assert s.count(old) == 1, name; files[name] = s.replace(old, new)
p = open(D + 'publish-crosses.py', encoding='utf-8').read(); o = "'patch-rings-46b.py', 'patch-rings-46c.py',"; assert p.count(o) == 1; files['publish-crosses.py'] = p.replace(o, o + " 'patch-rings-46d.py',"); compile(files['publish-crosses.py'], 'publish-crosses.py', 'exec')
for name, s in files.items(): print('%-36s %d characters' % (name, len(s)))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for name, s in files.items(): open(D + name, 'w', encoding='utf-8').write(s)
    print('written')
