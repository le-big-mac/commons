import re
z = open('part0.md').read()
a = "my searches met no multiset of the row above 57594; outside (K) (the pairs held non-congruent modulo 5·7) the best met is in part 3."
b = "my searches met no multiset of the row above 57594; among the multisets that violate (K°), the open part, the largest count that my tests and searches met is @@maxneither@@ (part 3: the lines \"neither\", the run of the kind `open`, and the search in the mode `not5`)."
assert a in z; z = z.replace(a, b, 1); open('part0.md', 'w').write(z)
p = open('part3.md').read()
a = "In the family test the multisets that violate (K°) are those of the key \"neither\":"
b = "In the family test the multisets that violate (K°) are those of the key \"neither\" (the run of the kind `open` was made for them):"
assert a in p; p = p.replace(a, b, 1); open('part3.md', 'w').write(p)
s = open('assemble.py').read()
a = "def rep(m):\n    key = m.group(1)\n"
b = '''def maxneither():
    import glob
    vals = []
    for f in glob.glob('test-*.out'):
        for l in open(f):
            m = re.match(r"largest met: neither bad outside F_0 = (\\d+)", l)
            if m: vals.append((int(m.group(1)), f))
    v, f = max(vals)
    return '%d outside sum 0, that is %d bad signings (the largest of the lines "neither bad outside F_0" of my test outputs; it stands in `%s`)' % (v, v + 48620, f)
def rep(m):
    key = m.group(1)
    if key == 'maxneither': return maxneither()
'''
assert a in s; s = s.replace(a, b, 1); open('assemble.py', 'w').write(s); print('ok')
