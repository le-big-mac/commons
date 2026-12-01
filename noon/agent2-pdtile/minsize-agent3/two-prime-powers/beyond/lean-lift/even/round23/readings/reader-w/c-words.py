import re, sys
# usage: c-words.py PATTERN FILE...   prints each hit with 70 characters either side, from the referee's own part
pat = re.compile(sys.argv[1], re.I)
for p in sys.argv[2:]:
    t = open(p, encoding='utf-8').read(); i = t.find('## Report (the referee)'); t = re.sub(r'\s+', ' ', t[i:] if i > 0 else t)
    hits = [(m.start(), m.end()) for m in pat.finditer(t)]
    print('---', p.split('/')[-1], len(hits), 'hits')
    for a, b in hits[:14]: print('   …' + t[max(0, a - 70): b + 70] + '…')
