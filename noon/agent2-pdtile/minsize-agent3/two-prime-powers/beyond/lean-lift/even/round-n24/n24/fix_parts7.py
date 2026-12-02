"""one-off (run after fix_parts6.py): the lines of the runs of test24.py / test24b.py are quoted with the largest values of the
main keys only (the values by heavy list stand in the output files); assemble24.py gets the placeholder @@T:file@@"""
import re
def rep(name, pairs):
    s = open(name).read()
    for old, new in pairs:
        assert s.count(old) == 1, (name, old[:70], s.count(old)); s = s.replace(old, new)
    open(name, 'w').write(s)
s = open('part3.md').read()
s, k = re.subn(r'@@F\*:(test-[a-z]+-\d+\.out):@@', r'@@T:\1@@', s); assert k == 10, k
old = "The runs:\n\n```"; assert s.count(old) == 1
s = s.replace(old, "The runs (first line as printed; of the line \"largest values met\" the main keys: the values by heavy list stand in the output files):\n\n```")
open('part3.md', 'w').write(s)
rep('assemble24.py', [
 ("    if key.startswith('F-:'):", "    if key.startswith('T:'):\n        name = key[2:]\n        if not os.path.exists(name): return '(no run: %s)' % name\n        ls = [l for l in open(name).read().split('\\n') if l.strip()]; assert ls[-1].startswith('largest values met: ') and 'no assertion failed' in ls[0], name\n        import ast; d = ast.literal_eval(ls[-1].split('met: ', 1)[1])\n        keys = ['Nprime', 'a', 'pure5', 'pure7', 'N5', 'N7', 'N11', 'N13', 'N17', 'a7', 'a11', 'a13', 'a17', 'not heavy']\n        return '\\n'.join(ls[:-1]) + '\\n   largest values met: ' + ', '.join('%s %d' % (k, d[k]) for k in keys if k in d)\n    if key.startswith('F-:'):"),
])
print('ok')
