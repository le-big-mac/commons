import sys, os
R = '/home/agent3/pq2/rule-drafts/round-sec35/'
def load(p): return open(p, encoding='utf-8').read()
pairs = [('note.candidate.md', ['sec17-eighteen.txt','sec33-eighteen-a.txt','sec33-eighteen-b.txt','sec34-eighteen.txt','sec34-files.txt','sec30-dots18.txt','files-entry.txt']),
         ('front.candidate.md', ['front-head.txt','front-sec34row.txt']),
         ('clock.candidate.md', ['clock-least.txt','clock-since.txt','clock-more.txt']),
         ('signs.candidate.md', ['signs-where.txt','signs-against3.txt','signs-three.txt'])]
for page, pieces in pairs:
    s = load(R + page)
    for f in pieces:
        t = load(R + f).rstrip('\n')
        n = s.count(t)
        print('=====', page, f, 'occurs', n)
        k = -1
        for i in range(n):
            k = s.index(t, k + 1)
            # section heading before
            h = s.rfind('\n## ', 0, k); he = s.find('\n', h + 1)
            print('  -- under heading:', s[h+1:he][:110])
            print('  -- before: …' + s[max(0, k-600):k].replace('\n', ' ⏎ '))
            print('  -- PIECE: ' + t[:200])
            print('  -- after: ' + s[k+len(t):k+len(t)+250].replace('\n', ' ⏎ '))
