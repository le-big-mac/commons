"""one-off (after fix_parts11.py): assemble24.py, B24B: for a bound the count shown must be the largest of the three (asserted); part3.md says so"""
def rep(name, pairs):
    s = open(name).read()
    for old, new in pairs:
        assert s.count(old) == 1, (name, old[:70], s.count(old)); s = s.replace(old, new)
    open(name, 'w').write(s)
rep('assemble24.py', [
 ("\\((attained|a bound)', l)", "\\((attained|a bound)(?:; the largest of three counts: (\\d+))?', l)"),
 ("            if g: out.append(", "            if g and g.group(8) == 'a bound': assert g.group(9) == g.group(2), l\n            if g: out.append("),
])
rep('part3.md', [
 ("for a bound the count is the largest of three):", "for a bound the count shown is the largest of the three, asserted by the assembling program):"),
])
print('ok')
