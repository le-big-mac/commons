"""one-off (run after fix_parts4.py): assemble24.py: a placeholder @@F-:file:prefix@@ that copies the lines without their multiset
(cut at '  B = '; the multisets stand in the output files); part3.md uses it for the lines of built24b.out, built24c.out and of
the searches C to F"""
def rep(name, pairs):
    s = open(name).read()
    for old, new in pairs:
        assert s.count(old) == 1, (name, old[:70], s.count(old)); s = s.replace(old, new)
    open(name, 'w').write(s)
rep('assemble24.py', [
 ("    if key.startswith('F*:'):", "    if key.startswith('F-:'):\n        _f, name, prefix = key.split(':', 2)\n        hits = [l.split('  B = ')[0].rstrip() for l in open(name).read().split('\\n') if l.startswith(prefix) and l.strip()]; assert hits, (name, prefix); return '\\n'.join(hits)\n    if key.startswith('F*:'):"),
])
rep('part3.md', [
 ("@@F*:built24b.out:heavy list@@", "@@F-:built24b.out:heavy list@@"),
 ("@@F*:built24c.out:(@@", "@@F-:built24c.out:(@@"),
 ("@@F*:srch-B-1925-few.out:END@@\n@@F*:srch-C-1001-random.out:END@@\n@@F*:srch-D-2695-best.out:END@@\n@@F*:srch-E-1925-nhbest.out:END@@\n@@F*:srch-F-5005-few.out:END@@",
  "@@F-:srch-B-1925-few.out:END@@\n@@F-:srch-C-1001-random.out:END@@\n@@F-:srch-D-2695-best.out:END@@\n@@F-:srch-E-1925-nhbest.out:END@@\n@@F-:srch-F-5005-few.out:END@@"),
 ("The quoted lines are copied from the output files by `assemble24.py`.", "The quoted lines are copied from the output files by `assemble24.py`; where a line ends without its multiset, the multiset stands in the output file named."),
])
print('ok')
