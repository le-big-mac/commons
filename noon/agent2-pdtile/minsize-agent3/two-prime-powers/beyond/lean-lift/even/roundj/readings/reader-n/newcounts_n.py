"""Reader of the numbers, second look: numbers in digits and counts in words that the changes brought into the four files
(those whose number of occurrences grew against the copies in as-first-read/), each with the words around it."""
import re
from collections import Counter
R = '/home/agent3/pq2/rule-drafts/round-sec48/'
def load(p): return open(R + p, encoding='utf-8').read()
WORDS = 'one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty thirty forty fifty sixty both each every none neither either first second third fourth last half twice once'.split()
pat = re.compile(r'(?<![\w.])\d[\d,]*(?:[.:/]\d+)*(?![\w])|\b(?:' + '|'.join(WORDS) + r')\b', re.I)
for f in ('section-48.draft.md', 'pieces48.md', 'index-line48.txt', 'owner-note48.txt'):
    old = load('as-first-read/' + f); new = load(f)
    co = Counter(m.group(0).lower().rstrip(',') for m in pat.finditer(old)); cn = Counter(m.group(0).lower().rstrip(',') for m in pat.finditer(new))
    print('=' * 12, f)
    oldsent = set(s.strip() for s in re.split(r'(?<=[.;:])\s+', old))
    for s in re.split(r'(?<=[.;:])\s+', new):
        s = s.strip()
        if s and s not in oldsent:
            toks = [m.group(0) for m in pat.finditer(s)]
            toks = [t for t in toks if cn[t.lower().rstrip(',')] > co[t.lower().rstrip(',')]]
            if toks:
                print('  [%s] %s' % (', '.join(toks), s[:230].replace('\n', ' ')))
