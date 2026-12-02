s = open('assemble.py').read()
old = "text = ''\nfor part in ('part0.md', 'part1.md', 'part2.md'):"
assert s.count(old) == 1
new = '''# ---- numbers of the other outputs, looked up
import subprocess
rowfiles = sorted(glob.glob('row-*.out'))
rowcount = 0; maxsp = 0
for f in rowfiles:
    assert os.path.getsize(f[:-4] + '.err') == 0, f
    t = read(f)
    m = re.search(r'family \\S+, seed \\d+: (\\d+) multisets of twenty-four elements', t); rowcount += int(m.group(1))
    m = re.search(r"largest S' met: (\\d+)", t); maxsp = max(maxsp, int(m.group(1)))
known = read('row-known.out')
knownwt = re.search(r'Wt\\(X u Z\\) = (\\d+)', known).group(1); knownpi = re.search(r'\\|Pi\\(X, Y\\)\\| = (\\d+)', known).group(1)
l11 = read('lift-eleven.out').splitlines()[0]
assert 'Z_467775: 3187820 bad signings' in l11
spec11 = re.search(r'spec 467775:(\\S+)', l11).group(1)
spec11 = '[' + ', '.join(x.split('*')[0] for x in spec11.split(',')) + ']'
assert all(x.endswith('*2') for x in re.search(r'spec 467775:(\\S+)', l11).group(1).split(','))
start = read('started.txt').strip()
end = subprocess.run(['date', '-u', '+%H:%M UTC'], capture_output=True, text=True).stdout.strip()
start = start.split(' ', 1)[1] if start.startswith('2026-12-02') else start

text = ''
for part in ('part0.md', 'part1.md', 'part2.md'):'''
s = s.replace(old, new)
old = "left = re.findall(r'@@[A-Z0-9:._-]+@@', text)"
assert s.count(old) == 1
new = """text = text.replace('@@REMARKL@@', read('parts/remarkL.md').rstrip('\\n'))
for k, v in (('ROWCOUNT', rowcount), ('MAXSP', maxsp), ('KNOWNWT', knownwt), ('KNOWNPI', knownpi), ('SPEC11', spec11), ('START', start), ('END', end), ('TOTALWITHN', total_withN)):
    text = text.replace('@@%s@@' % k, str(v))
""" + old
s = s.replace(old, new)
open('assemble.py', 'w').write(s)
