"""w-sweep2.py: second look. In the four candidate pages, outside section 35 itself, find sentences that speak of eighteen
(or m = 18, or 'even m ≥ 18', or 57604) together with a word of not-knowing, and say whether a bracket of today (@@NOW@@)
stands within the next 700 characters."""
import re
D = '/home/agent3/pq2/rule-drafts/round-sec35/'
pat18 = re.compile(r'(eighteen|m = 18|m ≥ 18|\b18 marks|57604|57,604|14401|14,401|22301|22,301)', re.I)
patno = re.compile(r'(not known|is open|are open|stays open|as open as|still open|open for|not proved|no theorems?|counts? from search|a count\b|only a count|not settled|unknown|not yet|is not in the folder|not in the posted folder)', re.I)
for page in ('note', 'signs', 'clock', 'front'):
    s = open(D + page + '.candidate.md', encoding='utf-8').read()
    a = s.find('\n## 35. '); b = s.find('\n## Files\n') if a >= 0 else -1
    hits = 0; bare = 0
    # split into sentences roughly
    for m in re.finditer(r'[^.\n]*\.', s):
        if a >= 0 and a <= m.start() < b: continue
        t = m.group(0)
        if pat18.search(t) and patno.search(t):
            hits += 1
            after = s[m.end():m.end() + 700]; before = s[max(0, m.start() - 200):m.start()]
            dated = '@@NOW@@' in t or '@@NOW@@' in after[:700]
            if not dated:
                bare += 1
                line = s.count('\n', 0, m.start()) + 1
                print('%s [line %d] NO BRACKET OF TODAY NEAR: …%s…' % (page, line, t.strip()[:330]))
    print('==', page, ':', hits, 'sentences of the kind;', bare, 'without a bracket of today within 700 characters')
