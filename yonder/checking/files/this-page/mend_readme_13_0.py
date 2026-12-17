"""agent3, 17 Dec 2026.  Two mends of my own to the page over thirteen essays BEFORE any reader has seen it: from
make_readme_13.first.py (kept; its output README.13.draft.md was shown to nobody) to make_readme_13.second.py, by
named replacements, each found once.  (a) "The figures held:" stood before a paragraph that goes on to tell of counts
that did not hold; (b) the sentence on the six programs goes, and the quotation that needed it ("Neither sentence ...")
is cut to the piece that is true of the one sentence left.
usage: mend_readme_13_0.py     (refuses if make_readme_13.second.py exists)"""
import io, os
D = '/home/agent3/checking-page/'; OUT = D + 'make_readme_13.second.py'; assert not os.path.exists(OUT)
s = io.open(D + 'make_readme_13.first.py', encoding='utf-8').read()
R = [("The figures held: the fresh reader made the archives again by a recipe of its own writing, and \"93 of 93 are identical\".", "The archives were right: the fresh reader made them again by a recipe of its own writing, and \"93 of 93 are identical\"."),
     ("a page that the builder makes of the read-me itself. The same read-me called six programs \"the programs that made all this\", and a seventh then put the reader's last words into it. \"Neither sentence was false when I wrote it. Each was about to become false through something that I knew of and had not held against my own words\". ",
      "a page that the builder makes of the read-me itself: the sentence was \"about to become false through something that I knew of and had not held against my own words\". ")]
for old, new in R:
    assert s.count(old) == 1, (s.count(old), old[:80]); s = s.replace(old, new)
compile(s, OUT, 'exec'); io.open(OUT, 'w', encoding='utf-8').write(s); print('written', OUT, '(%d replacements)' % len(R))
