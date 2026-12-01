"""Every sentence on the four pages that speaks of twenty-two elements or marks as open, between two numbers or not known.
Prints file, line, and the sentence cut to 300 characters around the hit.  usage: find_open22.py"""
import os, re
H = os.path.expanduser
PAGES = ['~/pq2/rule/beyond-up-sets.md', '~/pq2/rule/signs-where-it-stands.md', '~/door/README.md', '~/pq2/even-front.md']
A = re.compile(r'twenty-two|m = 22|β\(22\)|\b22 (marks|elements)|836930|836512|836120', re.I)
B = re.compile(r'open|between|not known|nothing says|no theorem|stays|stay\b|not β|unknown|only a count|from below', re.I)
n = 0
for p in PAGES:
    for i, line in enumerate(open(H(p), encoding='utf-8'), 1):
        for s in re.split(r'(?<=[.;:\]])\s+', line):
            if A.search(s) and B.search(s):
                m = A.search(s); a = max(0, m.start() - 120); n += 1
                print('%s:%d: …%s…' % (os.path.basename(p), i, s[a:a + 300].replace('\n', ' ')))
print(n, 'sentences')
