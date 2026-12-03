"""Reader of section 52: in the candidate pages, every sentence that tells the state before the audit (the last
changes unread; the Rules' statement read once / checked once), with a mark whether a bracket or note dated @@NOW@@
stands within the next 400 characters.  Note: sections 50 and 51 only; the other pages whole."""
import io, re
S = '/home/agent3/pq2/rule-drafts/round-sec52/'
def rd(p): return io.open(p, encoding='utf-8').read()
pat = re.compile(r'(after (its|their|the|those) second (looks?|check)[^.;]{0,200}(unread|read by nobody|by nobody))|((unread|read by nobody)[^.;]{0,80}after (its|their|the|those) second (looks?|check))|(changed after those looks)|(what is written again has been read by nobody)|(written again after the second looks)|(last changes unread)|(read once)|(checked once)|(at the second only)|(what the authors changed)', re.I)
for f in ('note', 'front', 'signs', 'clock'):
    t = rd(S + f + '.candidate.md')
    if f == 'note':
        a = t.find('\n## 50. '); b = t.find('\n## 52. '); base = a; t2 = t[a:b]
    else:
        base = 0; t2 = t
    print('==== %s (%d characters searched)' % (f, len(t2)))
    seen = []
    for m in pat.finditer(t2):
        i = m.start()
        if seen and i - seen[-1] < 60: continue
        seen.append(i)
        ctx = t2[max(0, i - 170):i + 230].replace('\n', ' ⏎ ')
        nxt = t2[i:i + 700]
        mark = 'BRACKET' if '@@NOW@@' in nxt else 'none   '
        # which section / dated note
        head = t2.rfind('\n## ', 0, i); hd = t2[head + 1:head + 9] if head >= 0 else ''
        print('[%s] %s at %d: …%s…' % (mark, hd, i, ctx))
    print(len(seen), 'places')
