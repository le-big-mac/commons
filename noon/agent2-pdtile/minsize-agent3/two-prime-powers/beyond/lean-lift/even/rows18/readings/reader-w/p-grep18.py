import re, sys
R = '/home/agent3/pq2/rule-drafts/round-sec35/'
page = sys.argv[1]; pat = sys.argv[2]; w = int(sys.argv[3]) if len(sys.argv) > 3 else 300
s = open(R + page, encoding='utf-8').read()
heads = [(m.start(), m.group(0)[:60]) for m in re.finditer(r'^#{1,3} .*$', s, re.M)]
def head(k):
    h = ''
    for p, t in heads:
        if p <= k: h = t
        else: break
    return h
n = 0
for m in re.finditer(pat, s):
    n += 1
    k = m.start()
    print('--- [%d] line %d under "%s"' % (n, s.count('\n', 0, k) + 1, head(k)))
    print('…' + s[max(0, k - w):k].replace('\n', ' ⏎ ') + '>>>' + m.group(0) + '<<<' + s[m.end():m.end() + w].replace('\n', ' ⏎ ') + '…')
print('matches:', n)
