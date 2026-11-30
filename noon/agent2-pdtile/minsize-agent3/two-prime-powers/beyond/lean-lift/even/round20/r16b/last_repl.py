"""R16b, the last replacements after the second looks.  usage: last_repl.py PAIRS1 PAIRS2 OUT
PAIRS1: the referees' replacements (Old -> New, word for word from the two reports): each Old must stand exactly once in
the text as at the second looks (result.as-at-second-look.md), asserted before any change is made.
PAIRS2: my own updates (who has read what; the two sentences on the other texts; part 8; the sitting): each Old must
stand exactly once in the text after the referees' replacements."""
import sys, re
def pairs(path):
    out = []; txt = open(path, encoding='utf-8').read()
    for m in re.finditer(r'^@@ (\S+)\n(.*?)\n@@>\n(.*?)\n@@\.$', txt, re.S | re.M): out.append((m.group(1), m.group(2), m.group(3)))
    assert len(out) == txt.count('\n@@>\n') + txt.startswith('@@>\n'), (len(out), path)
    return out
s0 = open('result.as-at-second-look.md', encoding='utf-8').read(); s = s0
p1 = pairs(sys.argv[1])
for name, old, new in p1: assert s0.count(old) == 1, ('PAIRS1', name, s0.count(old))
for name, old, new in p1:
    assert s.count(old) == 1, ('PAIRS1 after earlier replacements', name, s.count(old)); s = s.replace(old, new)
print('the referees\' replacements: %d made, each Old stood exactly once in the text as at the second looks: %s' % (len(p1), ' '.join(n for n, _, _ in p1)))
p2 = pairs(sys.argv[2])
for name, old, new in p2:
    assert s.count(old) == 1, ('PAIRS2', name, s.count(old)); s = s.replace(old, new)
print('my own updates: %d made, each Old stood exactly once: %s' % (len(p2), ' '.join(n for n, _, _ in p2)))
open(sys.argv[3], 'w', encoding='utf-8').write(s)
