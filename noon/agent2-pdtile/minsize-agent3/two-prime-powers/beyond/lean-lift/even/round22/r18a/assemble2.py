"""R18a, after the reports: put the parts together into result.md.  The line of the first sitting is copied from the text
as returned; the line of the second sitting has the time at which this program ran, by the system clock."""
import subprocess
parts = ['r0.md', 'r1a.md', 'r1b.md', 'r1c.md', 'r2a.md', 'r2b.md', 'r2c.md', 'r3head.md', 'r3tail.md', 'r3c.md', 'r4.md', 'r5.md', 'r6.md', 'r7.md', 'r8.md']
out = []
for p in parts:
    t = open(p).read().rstrip() + '\n'
    if p == 'r3tail.md':
        t = t.replace('@@SUMTESTS@@', '```\n' + open('sumtests.out').read().rstrip() + '\n```')
    if p == 'r3c.md':
        t = t.replace('@@AFTER@@', open('after2.out').read().rstrip())
    out.append(t)
ret = open('result.as-returned.md').read()
first = ret[ret.rindex('First sitting:'):].strip()
now = subprocess.run(['date'], capture_output=True, text=True).stdout.strip()
out.append(first + '\n\nSecond sitting, after the three referees\' reports: from the time that its first command printed (Tue Dec  1 04:25:57 UTC 2026, copied from its output) to the time at which this text was put together again (%s, by command).\n' % now)
txt = '\n'.join(out)
assert '@@' not in txt
open('result.md', 'w').write(txt)
print('result.md: %d characters, %d words' % (len(txt), len(txt.split())))
