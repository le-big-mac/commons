s = open('assemble.py').read()
def rep(a, b):
    global s
    assert s.count(a) == 1, a; s = s.replace(a, b)
rep("    p3 = p3.replace('@@INCLUDE %s@@' % name, cut(rd(name), 900 if name == 'tabh24.out' else 420))\n",
    "    p3 = p3.replace('@@INCLUDE %s@@' % name, cut(rd(name), 700 if name == 'tabh24.out' else 330))\nfor name in re.findall(r'@@FIRSTLINE (\\S+)@@', p3):\n    err = rd(name.replace('.out', '.err')).strip(); assert err == '', (name, err)\n    p3 = p3.replace('@@FIRSTLINE %s@@' % name, '# ' + name + '\\n' + cut(rd(name).split('\\n')[0], 420))\n")
rep("    runs.append('# ' + f + '\\n' + cut(rd(f), 420))\n", "    runs.append('# ' + f + '\\n' + cut(rd(f), 330))\n")
open('assemble.py', 'w').write(s)
s = open('part3.md').read()
for f in ('test-exc-175.out', 'test-M-875.out', 'test-top-1925.out', 'test-Eplus-875.out', 'test-C91-875.out', 'test-c5-175.out', 'test-C-875.out'):
    a = '@@INCLUDE %s@@' % f; assert s.count(a) == 1; s = s.replace(a, '@@FIRSTLINE %s@@' % f)
a = "They are not counted in the summary above:"
b = "They are not counted in the summary above (the first line of each output; the files have the rest):"
assert s.count(a) == 1; s = s.replace(a, b)
a = "a line longer than 900 characters in the table, 420 in the runs, is cut at \" …\""
b = "a line longer than 700 characters in the table, 330 in the runs, is cut at \" …\""
assert s.count(a) == 1; s = s.replace(a, b)
open('part3.md', 'w').write(s)
print('edit 15 made')
