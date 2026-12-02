"""stale.py: places of the candidate pages that still call twenty-four elements (or the bound for m = 24) open and
have no bracket of this section within the same paragraph after them."""
import re
D = '/home/agent3/pq2/rule-drafts/round-sec47/'
pats = [r'm ≥ 24', r'from 24 to 46', r'from m = 24 on', r'[Ff]rom twenty-four (marks )?on', r'twenty-four (elements |marks )?(stay|stays|is|are) (open|not known|unknown)', r'β\(24\)[^.\n]{0,60}(unknown|not known|open|not done)', r'for twenty-four[^.\n]{0,40}not known', r'up to twenty-three', r'three to twenty-three', r'No theorem for twenty-four', r'does not bound β\(24\)|do not bound β\(24\)|nothing here bounds β\(24\)', r'β\(24\) ≥', r'not yet about β\(24\)', r'nothing yet on β\(24\)']
for f in ('note', 'front', 'clock', 'signs'):
    t = open(D + f + '.candidate.md', encoding='utf-8').read()
    for pat in pats:
        for h in re.finditer(pat, t):
            end = t.find('\n', h.end()); end = len(t) if end < 0 else end
            rest = t[h.end():end]
            ok = ('@@NOW@@ UTC, 2 December' in rest) or ('@@NOW@@ UTC on 2 December' in rest)
            ln = t.count('\n', 0, h.start()) + 1
            sec = t.rfind('\n## ', 0, h.start()); head = t[sec + 1:t.find('\n', sec + 1)][:60] if sec >= 0 else ''
            if not ok:
                print('NO BRACKET AFTER: %s line %d (%s): …%s…' % (f, ln, head, t[max(0, h.start() - 160):h.end() + 120].replace('\n', ' ⏎ ')))
print('done')
