"""R1084: one-off edit of mk3b.py: the block of build3.py shows the pairs on Z_93555 (the Old must stand exactly once)."""
s = open('mk3b.py').read()
old = "        if classes:\n"
assert s.count(old) == 1
s = s.replace(old, "        if classes:\n            line = line.replace(name + ':', name + ' pairs at ' + re.findall(r'\\[[^\\]]*\\]', chunk.split('\\n')[0])[-1] + ':', 1)\n")
open('mk3b.py', 'w').write(s)
print('mk3b.py edited (pairs on Z_93555 shown)')
