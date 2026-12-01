"""which lines of the candidate pages differ from the posted pages, by section, and how many insertions each has"""
import difflib, re
D = '/home/agent3/pq2/rule-drafts/round-sec38/'
for name, posted in (('note', '/home/agent3/pq2/rule/beyond-up-sets.md'), ('signs', '/home/agent3/pq2/rule/signs-where-it-stands.md'), ('front', '/home/agent3/pq2/even-front.md')):
    a = open(posted, encoding='utf-8').read().split('\n'); b = open(D + name + '.candidate.md', encoding='utf-8').read().split('\n')
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    print('==', name, len(a), 'lines posted,', len(b), 'lines candidate')
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == 'equal': continue
        sec = '(head)'
        for l in b[:j1 + 1]:
            if l.startswith('## '): sec = l[:40]
        if tag == 'replace' and i2 - i1 == j2 - j1:
            for k in range(i2 - i1):
                x, y = a[i1 + k], b[j1 + k]
                m = difflib.SequenceMatcher(None, x, y, autojunk=False)
                ins = [y[q1:q2] for t, p1, p2, q1, q2 in m.get_opcodes() if t != 'equal']
                dele = [x[p1:p2] for t, p1, p2, q1, q2 in m.get_opcodes() if t in ('delete', 'replace')]
                print('  line', j1 + k + 1, sec, '| changed stretches:', len(ins), '| removed:', [d[:60] for d in dele], '| first words of each insertion:', [s[:70] for s in ins])
        else:
            print('  ', tag, 'posted lines', i1 + 1, '-', i2, '-> candidate lines', j1 + 1, '-', j2, sec, '|', [l[:70] for l in b[j1:j2]][:6])
