r"""R1064, after the reports: puts result.md together from the parts (as assemble.py did, with the parts added after the reports)."""
import re, os
def rd(f): return open(f).read()
fill = dict(l.rstrip('\n').split('=', 1) for l in open('fill.txt') if '=' in l)
p1 = rd('part1.md')
i7 = p1.index('**7. Theorem R1064'); p1 = p1[:i7] + rd('st7.md') + rd('st8.md') + rd('st9.md') + rd('st-added.md')
i5 = p1.index('**5. Lemma B'); p1 = p1[:i5] + rd('ins-Aplus-statement.md') + p1[i5:]
i7 = p1.index('**7. Theorem R1064'); p1 = p1[:i7] + rd('ins-Cprime-statement.md') + p1[i7:]
p2 = rd('part2.md')
iB = p2.index('**Proof of Lemma B.**'); p2 = p2[:iB] + rd('ins-Aplus-proof.md') + p2[iB:]
iT = p2.index('**Proof of Theorem R1064.**'); iL = p2.index('**Proof of Remark L.**')
p2 = p2[:iT] + rd('ins-Cprime-proof.md') + rd('pf7.md') + p2[iL:] + rd('pf9.md') + rd('pf-added.md')
p3 = rd('part3.tpl') + rd('part3b.tpl') + rd('part3c.tpl')
def inline(m):
    f = m.group(1)
    return rd(f).rstrip('\n') if os.path.exists(f) else '(missing: %s)' % f
p3 = re.sub(r'@FILE:([^@]+)@', inline, p3)
p4 = rd('part4.md').rstrip('\n') + '\n' + rd('part4b.md'); p5 = rd('part5.md').rstrip('\n') + '\n' + rd('part5b.md'); p6 = rd('part6.md').rstrip('\n') + '\n' + rd('part6b.md')
text = '\n'.join([rd('part0.md'), p1, p2, p3, p4, p5, p6, rd('part7.md'), rd('part8.md')])
for k, v in fill.items(): text = text.replace('@' + k + '@', v)
left = sorted(set(re.findall(r'@[A-Z0-9]+@', text)))
assert not left and '(missing: ' not in text, left
open('result.md', 'w').write(text)
print('result.md written: %d characters, %d lines' % (len(text), text.count('\n')))
