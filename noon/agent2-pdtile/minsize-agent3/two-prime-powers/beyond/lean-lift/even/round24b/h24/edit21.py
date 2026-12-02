s = open('assemble.py').read()
def rep(a, b):
    global s
    assert s.count(a) == 1, a; s = s.replace(a, b)
rep("cut(rd(name), 700 if name == 'tabh24.out' else 330))", "cut(rd(name), 450 if name == 'tabh24.out' else 210))")
rep("cut(rd(name).split('\\n')[0], 420))", "cut(famline(rd(name)), 210))")
rep("cut(rd(f).split('\\n')[0], 330))", "cut(famline(rd(f)), 210))")
rep("def rd(f): return open(f).read()\n", "def rd(f): return open(f).read()\ndef famline(text):\n    \"\"\"the line of a run's output that begins with 'family': the family, the modulus, the number of multisets, the cases found\"\"\"\n    l = [x for x in text.split('\\n') if x.startswith('family ')]; assert len(l) == 1, l\n    return l[0]\n")
open('assemble.py', 'w').write(s)
s = open('part3.md').read()
a = "a line longer than 700 characters in the table, 330 in the runs, is cut at \" …\""
b = "a line longer than 450 characters in the table, 210 elsewhere, is cut at \" …\""
assert s.count(a) == 1; s = s.replace(a, b)
a = "(the first line of each output, the program's own: the family, the modulus, the number of multisets and the cases found;"
b = "(the line of each output that begins with \"family\", the program's own: the family, the modulus, the number of multisets and the cases found;"
assert s.count(a) == 1; s = s.replace(a, b)
a = "They are not counted in the summary above (the first line of each output; the files have the rest):"
b = "They are not counted in the summary above (the same line of each output; the files have the rest):"
assert s.count(a) == 1; s = s.replace(a, b)
open('part3.md', 'w').write(s)
print('edit 21 made')
