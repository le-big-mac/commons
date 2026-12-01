"""R1444: puts result.md together from the parts and fills the placeholders @@KEY@@ from vals.json (values copied by hand from
the outputs named in part 3); T0 = the time of the oldest file of this folder, T1 = now, both read here by command (UTC)."""
import json, re, os, time
parts = ['title.md', 'part0.md', 'part1.md', 'part2.md', 'part3a.md', 'part3b3.md', 'part3b4.md', 'part3b5.md', 'part3c.md', 'part45.md', 'part6.md', 'part7.md']
vals = json.load(open('vals.json'))
vals['T0'] = time.strftime('%H:%M', time.gmtime(min(os.path.getmtime(f) for f in os.listdir('.'))))
vals['T1'] = time.strftime('%H:%M', time.gmtime())
out = []
for p in parts:
    s = open(p).read()
    for k, v in vals.items(): s = s.replace('@@%s@@' % k, v)
    out.append(s.rstrip('\n') + '\n')
txt = '\n'.join(out)
left = re.findall(r'@@\w+@@', txt); assert not left, left
open('result.md', 'w').write(txt); print('result.md: %d characters, %d lines; T0 %s, T1 %s' % (len(txt), txt.count('\n'), vals['T0'], vals['T1']))
