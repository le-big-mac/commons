#!/usr/bin/env python3
"""Make data/p1671/ from the typing of the 1671 print with the decisions of type/decisions.tsv laid on, and say what
was changed. Three changes only, each asserted on the typed line as it stands:
  leaf 24: the angle ADC, unread under a fold, is given as 55 0 10 (the reprint's figure);
  leaf 34: the concluded side printed "GE ou [delta][alpha]" is named G[epsilon];
  leaf 34: the page number 36 is 16.
The two places where the prints differ (YL on p.14, G[theta] on p.16) are left as the 1671 print has them."""
import os, glob, html
H = os.path.expanduser('~/picard/')
os.makedirs(H + 'data/p1671', exist_ok=True)
CH = {'p24.txt': [('ANGLE | ADC | ?? | ? | 1?', 'ANGLE | ADC | 55 | 0 | 10')],
      'p34.txt': [('SIDE | Donc | GE ou [delta][alpha] | 31894 | - | -', 'SIDE | Donc | G[epsilon] ou [delta][alpha] | 31894 | - | -'), ('PAGE | 36', 'PAGE | 16')]}
n = 0
for f in sorted(glob.glob(H + 'type/typed/p*.txt')):
    b = os.path.basename(f); s = html.unescape(open(f, encoding='utf-8').read())
    for old, new in CH.get(b, []):
        assert s.count(old + '\n') == 1, (b, old); s = s.replace(old + '\n', new + '\n'); n += 1; print('changed in', b, ':', old, '->', new)
    open(H + 'data/p1671/' + b, 'w', encoding='utf-8').write(s)
print('files', len(glob.glob(H + 'data/p1671/p*.txt')), 'changes', n)
