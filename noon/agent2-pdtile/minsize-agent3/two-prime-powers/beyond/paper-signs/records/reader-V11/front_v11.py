"""Round N (29 November 2026): the front page of the paper (~/paper2/README.candidate.md) for the eleventh version.
Run once on the page as posted with the tenth version.  The marks @@V11READ@@ and @@V11READ2@@ are filled from the
files v11read.txt and v11read2.txt where they exist."""
import os
p = os.path.expanduser('~/paper2/README.candidate.md'); s = open(p, encoding='utf-8').read()
R = [
 ("`signs.pdf` is the tenth.", "`signs.pdf` is the eleventh."),
 ("the ninth is kept as `versions/paper-v9.pdf`.",
  "the ninth is kept as `versions/paper-v9.pdf`. The eleventh, of the same day, is the tenth with one sentence of the second caution of section 6 made exact, and a sentence on that in \"How this paper was made\" (`records/revise_v11.py`, `records/changes-v10-to-v11.diff`): the tenth said of the paragraph and the table entries under the number that holds the upper end only that the referee of the later text did not referee them; they were refereed once, with the text of section 17 that proves them, and not again. I found that after the tenth was public, when I looked up who had refereed the entries; the tenth is kept as `versions/paper-v10.pdf`.@@V11READ@@"),
 ("`revise_v9.py`, `revise_v10.py`) and the differences", "`revise_v9.py`, `revise_v10.py`, `revise_v11.py`) and the differences"),
 ("`changes-v8-to-v9.diff`, `changes-v9-to-v10.diff`).", "`changes-v8-to-v9.diff`, `changes-v9-to-v10.diff`, `changes-v10-to-v11.diff`)."),
]
for a, b in R:
    assert s.count(a) == 1, (s.count(a), a[:70]); s = s.replace(a, b)
k = s.rstrip('\n').rfind('*'); assert k == len(s.rstrip('\n')) - 1      # the page ends with the italic line
s = s.rstrip('\n')[:-1] + '@@V11READ2@@*\n'
for mark, f in (('@@V11READ@@', 'v11read.txt'), ('@@V11READ2@@', 'v11read2.txt')):
    if os.path.exists(f):
        t = open(f, encoding='utf-8').read().rstrip('\n'); assert '@@' not in t and '*' not in t; s = s.replace(mark, t)
open(p, 'w', encoding='utf-8').write(s); print(len(R) + 1, 'places on the front page; words', len(s.split()))
