"""copy R: for each REQUIRED replacement of the seven second looks of the row texts: does its New stand in the final text,
and does its Old still stand?  (a word search of my own; reads only)"""
import re
B = '/home/agent3/lean/lift-check/even/rows18/'
def flat(s): return re.sub(r'\s+', ' ', s)
for text, reps in (('r14a', ('r14a1', 'r14a2', 'r14a3')), ('r10', ('r10a', 'r10b')), ('r8', ('r8a', 'r8b'))):
    F = flat(open(B + text + '/result.final.md', encoding='utf-8').read())
    W = flat(open(B + text + '/result.as-at-second-look.md', encoding='utf-8').read())
    for r in reps:
        t = open(B + 'report-referee-%s-2.md' % r, encoding='utf-8').read()
        k = t.index('## Report (the referee)')
        t = t[k:]
        nreq = 0
        for m in re.finditer(r'Old: (`+)(.*?)\1[ \t]*\n\s*(?:- )?New: (`+)(.*?)\3[ \t]*(?:\n|$)', t, re.S):
            above = [l for l in t[:m.start()].split('\n') if re.search(r'REQUIRED|OFFERED', l)]
            label = above[-1].strip()[:50] if above else '?'
            if 'REQUIRED' not in label:
                continue
            nreq += 1
            old, new = flat(m.group(2)), flat(m.group(4))
            print('%-6s | %-50s | old at 2nd look: %d | old in final: %d | new in final: %d' % (r, label, W.count(old), F.count(old), F.count(new)))
        print('%-6s required pairs: %d' % (r, nreq))
