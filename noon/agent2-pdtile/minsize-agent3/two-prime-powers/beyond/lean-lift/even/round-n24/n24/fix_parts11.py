"""one-off: shorter quotations (the full lines stand in tab24.out and built24b.out): @@LINEn:prefix@@ keeps the first n entries
of a table line; @@B24B@@ gives one short line for each heavy list from built24b.out"""
import re
def rep(name, pairs):
    s = open(name).read()
    for old, new in pairs:
        assert s.count(old) == 1, (name, old[:70], s.count(old)); s = s.replace(old, new)
    open(name, 'w').write(s)
rep('assemble24.py', [
 ("    if key.startswith('LINE:'): return line_of(tab, key[5:], 'tab24.out')",
  "    if key.startswith('LINE:'): return line_of(tab, key[5:], 'tab24.out')\n    m2 = re.match(r'LINE(\\d+):(.*)', key, re.S)\n    if m2:\n        l = line_of(tab, m2.group(2), 'tab24.out'); items = l.split('; '); k = int(m2.group(1))\n        return l if len(items) <= k else '; '.join(items[:k]) + '; … (%d more in tab24.out)' % (len(items) - k)\n    if key == 'B24B':\n        out = []\n        for l in open('built24b.out').read().split('\\n'):\n            g = re.match(r'heavy list (\\S+) on Z_1925: \\|N′\\| = (\\d+), signings outside sum 0 bad at a power of 5: (\\d+) = (\\d+) \\+ (\\d+), \\(a\\) = (\\d+); the number of Lemma N24 \\(b\\): (\\d+) \\((attained|a bound)', l)\n            if g: out.append('%s: |N′| = %s = (%s + %s) + %s; the number of Lemma N24 (b): %s (%s)' % (g.group(1), g.group(2), g.group(4), g.group(5), g.group(6), g.group(7), g.group(8) + (': asserted' if g.group(8) == 'attained' else '')))\n        assert len(out) == 13; return '\\n'.join(out)"),
])
s = open('part2b.md').read()
for prefix, k in (('twenty-four, pure powers of 5, sum not 0, every structure that is not heavy', 8), ('twenty-four, level of 7, a full group with a single element, from the top', 6),
                  ('twenty-four, level of 7, the full group without a single element, from the top', 6), ('twenty-four, level of 11, from the top', 5), ('twenty-four, level of 13, from the top', 4),
                  ('twenty-four, level of 11 at divisors prime to 15 (cofactor a power of 7), from the top', 6), ('every other structure of the lowest level of 5 with a signing', 6)):
    old = '@@LINE:%s@@' % prefix; assert s.count(old) == 1, prefix; s = s.replace(old, '@@LINE%d:%s@@' % (k, prefix))
open('part2b.md', 'w').write(s)
rep('part3.md', [
 ("@@F-:built24b.out:heavy list@@", "@@B24B@@"),
 ("the nine numbers called attained in Lemma N24 (b) are asserted, three multisets each):", "the nine numbers called attained in Lemma N24 (b) are asserted, three multisets each; a line reads: list: |N′| = (five equal sums + further signings at powers of 5) + (a); for a bound the count is the largest of three):"),
])
print('ok')
