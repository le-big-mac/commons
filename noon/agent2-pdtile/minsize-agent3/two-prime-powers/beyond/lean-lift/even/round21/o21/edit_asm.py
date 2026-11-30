"""one-off: assemble.py prints a repeated line 'ASSERTED ...' of the test outputs once"""
s = open('assemble.py').read()
a = "def file_block(name): return block(open(name).read())\n"
b = """SEEN = set()
def file_block(name):
    lines = []
    for l in open(name).read().rstrip('\\n').split('\\n'):
        if l.startswith('  ASSERTED'):
            if l in SEEN: l = '  ASSERTED in every multiset: (the same line as in the run of this program above)'
            else: SEEN.add(l)
        lines.append(l)
    return block('\\n'.join(lines))
"""
assert s.count(a) == 1; open('assemble.py', 'w').write(s.replace(a, b))
