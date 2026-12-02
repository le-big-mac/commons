"""one-off edit of mkresult.py after the reports: part 0 is taken from part0_new.md, part 8 from part8.md"""
s = open('mkresult.py').read()
old = "text = open('part01.md').read() + open('part2.md').read() + open('part37.md').read()\n"
assert old in s
new = old + "a = text.index('## (0) In short'); b = text.index('## (1) What is claimed')\ntext = text[:a] + open('part0_new.md').read().rstrip('\\n') + '\\n\\n' + text[b:]\ntext = text.rstrip('\\n') + '\\n' + open('part8.md').read()\n"
s = s.replace(old, new)
open('mkresult.py', 'w').write(s)
