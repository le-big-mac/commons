import re, glob, os
R = os.path.expanduser('~/lean/lift-check/even/round20/')
for k in ['t20a','t20b','t20c','r16a1','r16a2','r16a3','r866a','r866b','r1244a','r1244b','r1064a','r1064b']:
    t = open(R + 'report-referee-%s.md' % k, encoding='utf-8').read(); i = t.find('## Report (the referee)'); t = t[i:]
    for m in re.finditer(r'whole|read once|not referee', t):
        ln = t.count('\n', 0, m.start()) + 1
        print(k, 'line+%d' % ln, '…' + t[max(0, m.start() - 110):m.end() + 130].replace('\n', ' ') + '…')
