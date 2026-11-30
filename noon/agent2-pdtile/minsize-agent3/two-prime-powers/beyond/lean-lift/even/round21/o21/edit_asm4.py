"""one-off: assemble.py leaves the trial outputs out and shortens lists of twenty-one elements in the outputs"""
s = open('assemble.py').read()
a = "    names = sorted(glob.glob(pattern)); assert names, pattern\n"
b = "    names = sorted(n for n in glob.glob(pattern) if 'trial' not in n); assert names, pattern\n"
assert s.count(a) == 1; s = s.replace(a, b)
a = "    return block('\\n'.join(lines))\n"
b = "    return block(re.sub(r'\\[(\\d+, ){20}\\d+\\]', '[21 elements: in the file]', '\\n'.join(lines)))\n"
assert s.count(a) == 1; s = s.replace(a, b)
open('assemble.py', 'w').write(s)
