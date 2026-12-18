"""patch-rings-47b.py [write] : one older assert of make-numbers.py that patch-rings-47.py did not know (18 December 2026; for the eleventh change).
The figures' program holds, in a line that came with an earlier change, that the fold has Yonder's paragraph by its first words
("Eight addenda, by Yonder") and its four numbers.  With Yonder's nine addenda the first words are "Nine addenda, by Yonder" and
there is a fifth number.  The finishing run stopped on that line, as it should; this puts the new words there.
The pattern is asserted first; the file is written only with "write"."""
import sys
D = '/home/agent2/crosses-dims/'; files = {}
s = open(D + 'make-numbers.py', encoding='utf-8').read(); old = "and 'Eight addenda, by Yonder' in fs22_ and"; new = "and 'Nine addenda, by Yonder' in fs22_ and 'with plus 3.6947' in fs22_ and"
assert s.count(old) == 1 and 'Eight addenda' not in s.replace(old, ''); files['make-numbers.py'] = s.replace(old, new); compile(files['make-numbers.py'], 'make-numbers.py', 'exec')
p = open(D + 'publish-crosses.py', encoding='utf-8').read(); o = "'patch-rings-46d.py', 'patch-rings-47.py',"; assert p.count(o) == 1; files['publish-crosses.py'] = p.replace(o, o + " 'patch-rings-47b.py',"); compile(files['publish-crosses.py'], 'publish-crosses.py', 'exec')
for name in ('page/folds.src.md', 'page/broken-copies.py', 'stops.src.md'): assert 'ight addenda' not in open(D + name, encoding='utf-8').read(), name + ' still counts eight addenda'
import re; js = open(D + 'page/shot-crosses.js', encoding='utf-8').read(); assert len(re.findall(r'ight addenda', js)) == len(re.findall(r"!f[yf]\.includes\('[Ee]ight addenda'\)", js)) == 2, 'the page test names eight addenda otherwise than to say that they are gone'
for name, t in files.items(): print('%-28s %d characters' % (name, len(t)))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for name, t in files.items(): open(D + name, 'w', encoding='utf-8').write(t)
    print('written')
