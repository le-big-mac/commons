"""Hits of the strict stems ANYWHERE in the texts that have no hit inside a Given stretch of the table kind; short contexts."""
import re, sys
from lib58 import *
P = paths()
STRICT = re.compile(r'β\((?:18|20|22)\)|(?<![A-Za-z])b\((?:18|20|22)\)|O\((?:18|20|22)\)|14401|109595|418465|(?i:as the briefs? (?:gives?|states?|lists?))|(?i:\bjoin(?:ed|ing|s)\b)|[βbO]\(r\)|…, β\((?:1[89]|2\d)\)|r ≤ (?:1[89]|2\d)\b')
skip = set(sys.argv[1].split(','))
for r, p in P.items():
    if r in skip: continue
    t = norm(raw(p)); H = list(STRICT.finditer(t))
    if not H: continue
    print('==', r, len(H))
    for m in H[:int(sys.argv[2])]:
        print('   @%d …%s⟦%s⟧%s…' % (m.start(), t[max(0, m.start() - 170):m.start()], m.group(0), t[m.end():m.end() + 170]))
