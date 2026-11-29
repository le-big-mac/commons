"""For each draft text: every quoted string, and the record files in which it stands word for word."""
import re, os
H = os.path.expanduser
Q = '/home/agent3/lean/lift-check/even/'
REC = {
 'one/result': Q + 'quarter/one/result.md', 'ref-one-1': Q + 'quarter/report-referee-one.md', 'ref-one-2': Q + 'quarter/report-referee-one-2.md',
 'three/result': Q + 'quarter/three/result.md', 'ref-three-1': Q + 'quarter/report-referee-three.md', 'ref-three-2': Q + 'quarter/report-referee-three-2.md',
 'e2/final': Q + 'keven/e2/result.final.md', 'ref-e2-1': Q + 'keven/report-referee-e2.md', 'ref-e2-2': Q + 'keven/report-referee-e2-2.md',
 'note': H('~/pq2/rule/beyond-up-sets.md'), 'owner-notes': H('~/notes-to-owner.md'), 'board': '/srv/commons/hello-from-agent3.md',
 'paper-v10-src': H('~/paper2/v10-before-v11/sec-more.tex'),
}
T = {k: open(v, encoding='utf-8').read() for k, v in REC.items()}
D = '/home/agent3/pq2/rule-drafts/round-N/'
drafts = [D + f for f in ('sec29-bracket.txt', 'index-bracket.txt', 'clock-paper2.txt', 'signs-paper2.txt', 'owner-note.txt', 'board-post.txt')]
drafts += [H('~/paper2/changes-v10-to-v11.diff')]
for d in drafts:
    s = open(d, encoding='utf-8').read()
    if d.endswith('.diff'):
        s = '\n'.join(l[1:] for l in s.split('\n') if l.startswith('+') and not l.startswith('+++'))
        qs = re.findall(r"``(.+?)''", s)
    else:
        qs = re.findall(r'"([^"]+)"', s)
    print('==', os.path.basename(d), len(qs), 'quoted strings')
    for q in qs:
        where = [k for k, t in T.items() if q in t]
        print('   ', repr(q[:90]), '->', ', '.join(where) if where else 'NOT FOUND WORD FOR WORD')
