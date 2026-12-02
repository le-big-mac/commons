"""cnt.py: counts per text of my own stems, anywhere in the text (line breaks taken out)."""
import re, sys
from rlib import *
P = paths()
SEP = r'[\s,.   ]?'
ST = [('b18', r'β\s?\(\s?18\s?\)|β_?\{?18\}?|β18|\bbeta\(18\)'), ('b20', r'β\s?\(\s?20\s?\)|β_?\{?20\}?|β20|\bbeta\(20\)'), ('b22', r'β\s?\(\s?22\s?\)|β_?\{?22\}?|β22|\bbeta\(22\)'),
      ('bb18', r'(?<![A-Za-z])b\s?\(\s?18\s?\)'), ('bb20', r'(?<![A-Za-z])b\s?\(\s?20\s?\)'), ('bb22', r'(?<![A-Za-z])b\s?\(\s?22\s?\)'),
      ('O18', r'O\s?\(\s?18\s?\)'), ('O20', r'O\s?\(\s?20\s?\)'), ('O22', r'O\s?\(\s?22\s?\)'),
      ('57604', '57' + SEP + '604'), ('219190', '219' + SEP + '190'), ('836930', '836' + SEP + '930'),
      ('8984', r'(?<!\d)8' + SEP + r'984(?!\d)'), ('34434', r'(?<!\d)34' + SEP + r'434(?!\d)'), ('131498', '131' + SEP + '498'),
      ('14401', '14' + SEP + '401'), ('109595', '109' + SEP + '595'), ('418465', '418' + SEP + '465'),
      ('brief', r'(?i)as (?:the|its|my|their) (?:round\'?s? )?briefs? '), ('briefgives', r'(?i)briefs?\b[^.;]{0,40}\b(?:gives?|gave|states?|stated|lists?|names?|says?|tells?)'), ('joined', r'(?i)\bjoin'),
      ('GIVEN', r'GIVEN'), ('given', r'\bgiven\b'), ('Given', r'\bGiven\b')]
print('role ' + ' '.join(n for n, _ in ST))
for r, p in P.items():
    t = norm(raw(p))
    print(r, ' '.join('%s=%d' % (n, len(re.findall(q, t))) for n, q in ST if re.search(q, t)))
