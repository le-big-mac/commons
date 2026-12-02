s = open('assemble.py').read()
old = "line = re.sub(r': A = \\[[^\\]]*\\] on Z_', ': on Z_', line)"
assert s.count(old) == 1, s.count(old)
s = s.replace(old, "line = re.sub(r': A = \\[[^\\]]*\\] on Z_\\d+:', ':', line)")
open('assemble.py', 'w').write(s); print('patched 14')
