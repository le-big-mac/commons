"""one-off: two sentences of the new part 0 (the failed over-assertion of my own test is named there too; a capital);
mk_result.py checks the seven met values of Statement 15 against the outputs of run (b)"""
def sub(path, pairs):
    s = open(path, encoding='utf-8').read()
    for old, new in pairs:
        assert s.count(old) == 1, (path, old[:70], s.count(old))
        s = s.replace(old, new)
    open(path, 'w', encoding='utf-8').write(s)
sub('result.src.1.md', [
 ('no assertion of a statement failed. The added statements are asserted', 'no assertion of a statement failed (one assertion of a test of mine that claimed more than any statement, |R| = W for every laying, did fail and was taken out: part 3 (8)). The added statements are asserted'),
 ('(@@RETURNED@@ Revised after', '(@@RETURNED@@ revised after'),
])
sub('mk_result.py', [("assert 'after2.py: every assertion passed' in af2\n",
  "assert 'after2.py: every assertion passed' in af2\nfor s_ in (\"(6,6,4,4,4): largest S' outside N' met: both heavy 4608\", \"(8,4,4,4,4): largest S' outside N' met: both heavy 8706\", \"(10,4,4,4,2): largest S' outside N' met: both heavy 4736\", \"(6,6,6,4,2): largest S' outside N' met: both heavy 4352\", \"(8,6,4,4,2): largest S' outside N' met: both heavy 8192\", \"(8,6,6,2,2): largest S' outside N' met: both heavy 7712\", \"(8,8,4,2,2): largest S' outside N' met: both heavy 7680\"):\n    assert s_ in rb, s_\n")])
print('ok')
