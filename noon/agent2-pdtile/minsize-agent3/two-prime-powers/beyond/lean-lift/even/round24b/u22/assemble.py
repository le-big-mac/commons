"""puts result.md together from the parts; the table of the runs and the lines of the named multisets are read from the output files"""
import subprocess, sys, datetime, re
summ = subprocess.run([sys.executable, '-B', 'summ.py'], capture_output=True, text=True, check=True).stdout.rstrip()
named = []
KEEP = ('kind 17 beside five equal sums, list (6, 6, 4, 4, 2)', 'kinds 13 and 17', 'minimal divisors 7 and 95', 'minimal divisors 11 and 85', "U20's twenty elements with |Exc| = 12, and its element 3430", 'minimal divisors 175 and 143')
for line in open('named-100.out'):
    if line.startswith('MODE named'): break
    line = line.rstrip()
    if not line.startswith(KEEP): line = re.sub(r': A = \[[^\]]*\] on Z_\d+:', ':', line)
    named.append(line)
rec = '\n'.join(l.rstrip() for l in open('recount.out') if 'second count' in l or l.startswith('recount:'))
assert rec.count('EQUAL') == 12 and 'every one equal' in rec
t3 = open('part3.tmpl.md').read().replace('@@SUMM@@', summ).replace('@@NAMED@@', '\n'.join(named)).replace('@@RECOUNT@@', rec).replace('@@THREE@@', open('three22.out').read().rstrip())
now = datetime.datetime.now(datetime.timezone.utc).strftime('%H:%M UTC on %-d %B %Y')
second = re.search(r'this text was put together at ([0-9:]+ UTC)', open('result.as-at-second-look.md').read()).group(1)
import os
first = datetime.datetime.fromtimestamp(os.path.getmtime('cnt22.py'), datetime.timezone.utc).strftime('%H:%M UTC')
chk = subprocess.run([sys.executable, '-B', 'checknums.py'], capture_output=True, text=True, check=True).stdout.strip()
print(chk)
parts = [open('part0.md').read().replace('@@NOW@@', now).replace('@@FIRST@@', first).replace('@@SECOND@@', second), open('part1.md').read(), open('part2.md').read(), t3] + [open('part%d.md' % i).read() for i in (4, 5, 6, 7, 8)]
txt = '\n'.join(p.rstrip() + '\n' for p in parts)
assert '@@' not in txt, re.findall(r'@@\w+@@', txt)
open('result.md', 'w').write(txt)
print('result.md: %d words, %d lines' % (len(txt.split()), txt.count('\n')))
