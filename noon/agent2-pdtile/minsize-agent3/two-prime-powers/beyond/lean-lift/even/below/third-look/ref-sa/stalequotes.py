# stalequotes.py -- every quoted string of the ten other final texts: is it in sa's final text, or only in
# sa's copy as at the second looks (a stale quotation)?  Also: sentences of the other texts that carry an old
# clause of sa's (a list of old phrases).
import re
B = '/home/agent3/lean/lift-check/even/below/'
def norm(s): return re.sub(r'\s+', ' ', s).replace('\\*', '*').replace('**', '')
FIN = norm(open(B + 'sa/result.final.md', encoding='utf-8').read())
OLD = norm(open(B + 'sa/result.as-at-second-look.md', encoding='utf-8').read())
oldphr = ['so (S1) fails at 26', 'at no other even m up to 200', 'It is needed from 38 on only', 'the first that can is the pattern 37',
          'of the three referees has met', '6624 signings', '4.6 per cent', 'at most 1.0560 times', 'So below 70 elements',
          'which is 83.0 to 91.8 per cent of the bound below', 'For (0): nothing', 'over all sets of places', 'each checked by me as said',
          'has been read by nobody; not in Lean', 'what the revision added has been read by nobody', 'four findings of the referees',
          'a second program for U(m)', 'the prime power terms proved without any weight', '3.4·10⁻¹²', 'I formed neither']
for r in ['r', 'j', 't26', 'sb', 'l1', 'n1', 't200', 'l2a', 'l2b', 'e']:
    t = norm(open(B + r + '/result.final.md', encoding='utf-8').read())
    qs = set(m.group(1) for m in re.finditer(r'"([^"]{25,900})"', t))
    qs |= set(m.group(1) for m in re.finditer(r'“([^”]{25,900})”', t))
    inboth = [q for q in qs if q in FIN and q in OLD]
    finonly = [q for q in qs if q in FIN and q not in OLD]
    oldonly = [q for q in qs if q not in FIN and q in OLD]
    print('== %-5s quoted strings (25 characters or more): %d; found in sa final and old: %d; in final only: %d; in OLD ONLY: %d' % (r, len(qs), len(inboth), len(finonly), len(oldonly)))
    for q in oldonly:
        print('     OLD ONLY: "' + q[:400] + '"')
    for q in finonly:
        print('     final only: "' + q[:200] + '"')
    for ph in oldphr:
        for m in re.finditer(re.escape(ph), t):
            print('     old phrase [%s]: … %s …' % (ph, t[max(0, m.start() - 200):m.end() + 200]))
