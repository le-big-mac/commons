"""one-off: assemble.py fills @@HEADS:pattern@@ (the first line of each output up to its count) and @@TAILk:name@@"""
s = open('assemble.py').read()
a = "    s = re.sub(r'@@FILE:([^@]+)@@', lambda mo: file_block(mo.group(1)), s)\n"
b = a + """    s = re.sub(r'@@TAIL(\\d+):([^@]+)@@', lambda mo: tail_block(mo.group(2), int(mo.group(1))), s)
    s = re.sub(r'@@HEADS:([^@]+)@@', lambda mo: heads(mo.group(1)), s)
"""
assert s.count(a) == 1; s = s.replace(a, b)
a = "def many(pattern):\n"
b = """def shorten(txt): return re.sub(r'\\[(\\d+, ){20}\\d+\\]', '[21 elements: in the file]', txt)
def tail_block(name, k): return block(shorten('\\n'.join(open(name).read().rstrip('\\n').split('\\n')[-k:])))
def heads(pattern):
    names = sorted(n for n in glob.glob(pattern) if 'trial' not in n); assert names, pattern
    return block('\\n'.join('%s: %s' % (n, open(n).readline().split('; by family')[0]) for n in names))
""" + a
assert s.count(a) == 1; s = s.replace(a, b)
open('assemble.py', 'w').write(s)
