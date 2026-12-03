# Looks up, in the coordinator's two messages to the author, what the text says of them; and in the author's outputs the numbers of the new lines.
import re
E = '/home/agent3/lean/lift-check/even/below/'
def norm(s):
    return re.sub(r'\s+', ' ', s)
def show(path, pats, w=300, maxn=4):
    with open(path, encoding='utf-8') as f:
        t = norm(f.read())
    print('\n#### ' + path + '  (%d chars)' % len(t))
    for p in pats:
        ms = list(re.finditer(p, t))
        print('  == %r : %d' % (p, len(ms)))
        for m in ms[:maxn]:
            print('       …' + t[max(0, m.start() - w): m.end() + w] + '…')
show(E + 'message-j-after-referees.txt', [r'8\.2', r'T24\'s "Given" names', r'stems', r'three briefs'])
show(E + 'message-j-last.txt', [r'three sentences', r'14', r'11 minutes', r'held', r'message'], w=220, maxn=3)
