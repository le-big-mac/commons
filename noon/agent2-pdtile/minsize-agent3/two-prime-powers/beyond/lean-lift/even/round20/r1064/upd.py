r"""R1064: the bringing up to date after the second looks (who has read what; the other texts; the two footings; the test of
the pair with 828).  Reads upd.txt: blocks "@@ name", "--- old", "--- new".  Each old is asserted to stand exactly once in the parts."""
PARTS = ['part0.md', 'part1.md', 'ins-Aplus-statement.md', 'ins-Cprime-statement.md', 'st7.md', 'st8.md', 'st9.md', 'st-added.md', 'part2.md', 'ins-Aplus-proof.md', 'ins-Cprime-proof.md', 'pf7.md', 'pf9.md', 'pf-added.md', 'part3.tpl', 'part3b.tpl', 'part3c.tpl', 'part4.md', 'part4b.md', 'part5.md', 'part5b.md', 'part6.md', 'part6b.md', 'part7.md', 'part8.md']
blocks = open('upd.txt').read().split('\n@@ ')
blocks[0] = blocks[0][3:]
n = 0
for b in blocks:
    name, rest = b.split('\n--- old\n', 1); old, new = rest.split('\n--- new\n', 1); new = new.rstrip('\n'); old = old.rstrip('\n')
    hits = [(f, open(f).read().count(old)) for f in PARTS]; hits = [(f, c) for f, c in hits if c]
    assert len(hits) == 1 and hits[0][1] == 1, ('not exactly once in the parts', name, hits)
    f = hits[0][0]; s = open(f).read(); open(f, 'w').write(s.replace(old, new)); n += 1; print('   %s  [%s]' % (name, f))
print('%d stretches brought up to date' % n)
