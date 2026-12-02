# Referee, second look: N24's words on "heavy", with the line breaks taken out; and where the revised text names the step of P1010'
import re
E = '/home/agent3/lean/lift-check/even/'
t = re.sub(r'\s+', ' ', open(E + 'round-n24/n24/result.final.md', encoding='utf-8').read())
i = t.index('Setting and words')
seg = t[i:i + 6000]
for m in list(re.finditer(r'heavy', seg))[:6]:
    print('N24, "Setting and words" +%d: ...%s...' % (m.start(), seg[max(0, m.start() - 170):m.start() + 200]))
for nd in ('thirteen heavy lists', 'thirteen lists of five even sizes with sum 24', 'is *heavy* if', 'is heavy if', 'one full group at a level of 5 with one of them'):
    print('N24: %r: %d time(s)' % (nd, t.count(nd)))
x = re.sub(r'\s+', ' ', open(E + 'round24e/p24/result.as-at-second-look.md', encoding='utf-8').read())
for m in re.finditer('P1010′', x):
    print('revised text, P1010′ at %d: ...%s...' % (m.start(), x[max(0, m.start() - 110):m.start() + 90]))
