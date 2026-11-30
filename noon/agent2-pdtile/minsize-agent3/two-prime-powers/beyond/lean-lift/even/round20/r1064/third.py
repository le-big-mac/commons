r"""R1064: the replacements after the two third looks.  Reads third.txt (blocks "@@ name", "--- old", "--- new").  A block whose
name begins with REF is a referee's replacement: its Old is asserted to stand exactly once in the text as the third looks read
it (result.after-last-replacements.md).  Every Old is asserted to stand exactly once in the parts."""
PARTS = ['part0.md', 'part1.md', 'ins-Aplus-statement.md', 'ins-Cprime-statement.md', 'st7.md', 'st8.md', 'st9.md', 'st-added.md', 'part2.md',
         'ins-Aplus-proof.md', 'ins-Cprime-proof.md', 'pf7.md', 'pf9.md', 'pf-added.md', 'part3.tpl', 'part3b.tpl', 'part3c.tpl', 'part4.md', 'part4b.md',
         'part5.md', 'part5b.md', 'part6.md', 'part6b.md', 'part7.md', 'part8.md']
frozen = open('result.after-last-replacements.md').read()
blocks = open('third.txt').read().split('\n@@ '); blocks[0] = blocks[0][3:]; n = 0
for b in blocks:
    name, rest = b.split('\n--- old\n', 1); old, new = rest.split('\n--- new\n', 1); old = old.rstrip('\n'); new = new.rstrip('\n')
    if name.startswith('REF'): assert frozen.count(old) == 1, ('not exactly once in the frozen text', name, frozen.count(old))
    hits = [(f, open(f).read().count(old)) for f in PARTS]; hits = [(f, c) for f, c in hits if c]
    assert len(hits) == 1 and hits[0][1] == 1, ('not exactly once in the parts', name, hits)
    f = hits[0][0]; s = open(f).read(); open(f, 'w').write(s.replace(old, new)); n += 1; print('   %s  [%s]' % (name, f))
print('%d replacements made' % n)
