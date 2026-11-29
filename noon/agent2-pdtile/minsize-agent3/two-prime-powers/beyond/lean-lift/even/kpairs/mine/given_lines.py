"""agent3, 29 November 2026.  The "Given" lines of the texts of a round, by command, for a combination text:
for each text, every line of its statements that has "*Given", from that word on, under the last statement heading
seen before it (a line that begins with "**" or "> **").  Section 1 of each text only (up to its "## 2").
usage: given_lines.py FILE [FILE ...]   (prints Markdown)"""
import re, sys
for f in sys.argv[1:]:
    t = open(f, encoding='utf-8').read()
    a = re.search(r'\n## (1\.|0\.|What is claimed)', t); b = re.search(r'\n## (2\.|§2)', t)
    head = t[(a.start() if a else 0):(b.start() if b else len(t))]
    print('### ' + f + '\n')
    last = '(before the first statement)'
    for line in head.split('\n'):
        m = re.match(r'\s*(?:> )?\*\*([^*]{3,90})', line)
        if m: last = m.group(1).strip()
        k = line.find('*Given')
        if k >= 0: print('- **' + last + '** ' + line[k:].strip() + '\n')
