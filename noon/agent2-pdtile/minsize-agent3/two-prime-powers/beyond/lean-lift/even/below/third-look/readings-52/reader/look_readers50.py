"""Reader of section 52: what the readers of section 50 said of the two things that section 52 calls "its weakest
point" (the changes unread after the second looks; the Rules' statement read once).  Three named report files."""
import io, re
D = '/home/agent3/lean/lift-check/even/below/readings/'
def sents(par): return [s for s in re.split(r'(?<=[.;:!?])\s+(?=[A-Z("*`\[|−\-0-9])', par) if s.strip()]
for f in ('report-reader-words.md', 'report-reader-words-2.md', 'report-reader-numbers.md'):
    t = io.open(D + f, encoding='utf-8').read(); i = t.find('## Report'); body = re.sub(r'\s+', ' ', t[max(i, 0):])
    S = sents(body)
    print('=== %s: %d words in the report part, %d sentences' % (f, len(body.split()), len(S)))
    for pat in (r'weakest|weak point|weakest point', r'read once|not twice|once and not', r'read by nobody|unread|after (its|their|the) second looks?'):
        hits = [s for s in S if re.search(pat, s, re.I)]
        print('  -- /%s/: %d sentences' % (pat, len(hits)))
        for s in hits[:7]: print('     * ' + s[:430])
