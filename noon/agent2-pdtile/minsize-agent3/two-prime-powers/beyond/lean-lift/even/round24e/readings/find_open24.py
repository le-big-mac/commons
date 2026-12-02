"""Every sentence on the four pages that speaks of twenty-four elements (by name, by a range that begins at it or
below it and has no upper end short of it, or by one of its numbers) and marks something as open, between two
numbers, not known or only counted.  Prints file, line, and the sentence cut around the hit.  usage: find_open24.py"""
import os, re
H = os.path.expanduser
PAGES = ['~/pq2/rule/beyond-up-sets.md', '~/pq2/rule/signs-where-it-stands.md', '~/door/README.md', '~/pq2/even-front.md']
A = re.compile(r'twenty-four|m = 24|β\(24\)|\b24 (marks|elements)|3206110|3261692|501954|m ≥ 2[0-4]\b|even m ≥ \d+|from twenty-(two|four) on|from 2[24] (on|to)|larger even|every even m|each given even', re.I)
B = re.compile(r'open|between|not known|nothing says|no theorem|stays|stay\b|not β|unknown|only a count|from below|not proved|not closed|not done|counts, no', re.I)
n = 0
for p in PAGES:
    for i, line in enumerate(open(H(p), encoding='utf-8'), 1):
        for s in re.split(r'(?<=[.;:\]])\s+', line):
            if A.search(s) and B.search(s):
                m = A.search(s); a = max(0, m.start() - 140); n += 1
                print('%s:%d: …%s…' % (os.path.basename(p), i, s[a:a + 320].replace('\n', ' ')))
print(n, 'sentences')
