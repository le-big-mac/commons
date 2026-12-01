"""Role O23.  One-off edit of assemble.py and of text/p3.md, text/p6.md: a sentence on the column III of the rows,
which says by the outputs whether III(B) was ever met with a signing."""
s = open('assemble.py').read()
old = "    if kind == 'MERGED': return MERGED\n"
assert s.count(old) == 1
s = s.replace(old, old + "    if kind == 'IIINOTE':\n        r3 = MX['III_ratio']\n        return ('The column III of the rows was never met with a signing: III(B) was empty in every multiset of the runs (`III_ratio`), so the bounds of that column are not tested.' if r3[0] == 0 else 'The column III of the rows was met with signings; the largest quotient by its bound is in `III_ratio`: %s.' % (r3,))\n")
open('assemble.py', 'w').write(s)
s = open('text/p3.md').read()
old = 'at the shape (4,3^6) the largest is in `D7out_nosingle` of the runs of the final program, if that family met it).'
assert s.count(old) == 1
s = s.replace(old, 'the shape (4,3^6) was met with signings in the number of multisets D named in the block of numbers, and its largest number is at most `D7out_nosingle`). @@IIINOTE@@')
open('text/p3.md', 'w').write(s)
s = open('text/p6.md').read()
old = 'Many rows of Lemma S23 were met by a few multisets or by none;'
assert s.count(old) == 1
s = s.replace(old, 'Many rows of Lemma S23 were met by a few multisets or by none, and part 3 says whether the column III was ever met with a signing;')
open('text/p6.md', 'w').write(s)
