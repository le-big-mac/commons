"""R18a: put the parts together into result.md (text only; the block of part 3 is the output of sumtests.py; the last
line has the time at which this program ran, by the system clock)."""
import subprocess
parts = ['r0.md', 'r1a.md', 'r1b.md', 'r2a.md', 'r2b.md', 'r3head.md', 'r3tail.md', 'r4.md', 'r5.md', 'r6.md', 'r7.md']
out = []
for p in parts:
    t = open(p).read().rstrip() + '\n'
    if p == 'r3tail.md':
        block = open('sumtests.out').read().rstrip()
        t = t.replace('@@SUMTESTS@@', '```\n' + block + '\n```')
    out.append(t)
now = subprocess.run(['date'], capture_output=True, text=True).stdout.strip()
out.append('First sitting: from the time that my first command printed (Tue Dec  1 02:00:46 UTC 2026, copied from its output) to the time at which this text was put together (%s, by command).\n' % now)
txt = '\n'.join(out)
assert '@@' not in txt and 'Hypothesis N' not in txt.replace('(Hypothesis N:', '')
open('result.md', 'w').write(txt)
print('result.md: %d characters, %d words' % (len(txt), len(txt.split())))
