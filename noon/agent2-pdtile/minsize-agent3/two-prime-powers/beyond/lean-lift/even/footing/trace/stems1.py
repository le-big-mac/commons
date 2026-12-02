import re, sys
from lib58 import *
P = paths()
STEMS = [('beta18', r'β\(18\)'), ('beta20', r'β\(20\)'), ('beta22', r'β\(22\)'), ('b18', r'(?<![A-Za-z])b\(18\)'), ('b20', r'(?<![A-Za-z])b\(20\)'), ('b22', r'(?<![A-Za-z])b\(22\)'),
 ('O18', r'O\(18\)'), ('O20', r'O\(20\)'), ('O22', r'O\(22\)'), ('57604', r'57604'), ('219190', r'219190'), ('836930', r'836930'), ('8984', r'(?<!\d)8984(?!\d)'), ('34434', r'(?<!\d)34434(?!\d)'), ('131498', r'131498'),
 ('14401', r'14401'), ('109595', r'109595'), ('418465', r'418465'), ('briefgives', r'(?i)as the briefs? (?:of [^.;,]{0,40} )?(?:gives?|states?|lists?)'), ('joined', r'(?i)\bjoin(?:ed|ing|s)?\b'), ('Given', r'Given'), ('GIVEN', r'GIVEN'), ('given', r'\bgiven\b')]
print('role', ' '.join(n for n, _ in STEMS))
for r, p in P.items():
    t = norm(raw(p))
    print(r, ' '.join('%d' % len(re.findall(pat, t)) for n, pat in STEMS))
