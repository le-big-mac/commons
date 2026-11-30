"""words-diff.py OLD-WORDS.txt NEW-WORDS.txt : the sentences (of files made by words.py) that stand in one and not in the other,
for a reader who has read OLD and is to read only what changed."""
import re, sys
def sents(p):
    out = []
    for line in open(p, encoding='utf-8').read().split('\n'):
        out += [s.strip() for s in re.split(r'(?<=[.!?”)])\s+(?=[A-Z“(])', line) if s.strip()]
    return out
a, b = sents(sys.argv[1]), sents(sys.argv[2]); sa, sb = set(a), set(b)
print('SENTENCES OF THE PAGE AS YOU READ IT THAT ARE GONE OR CHANGED (%d of %d):' % (len([s for s in a if s not in sb]), len(a)))
for s in a:
    if s not in sb: print('  - ' + s)
print('\nSENTENCES THAT ARE NEW OR CHANGED (%d of %d):' % (len([s for s in b if s not in sa]), len(b)))
for s in b:
    if s not in sa: print('  + ' + s)
