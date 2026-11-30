import re
t = open('../note.candidate.md', encoding='utf-8').read().split('\n')
sec = None
for i, l in enumerate(t):
    m = re.match(r'## (\d+)\. ', l)
    if m: sec = m.group(1)
    if l.startswith('## Files'): sec = 'Files'
    if sec == '36': continue
    for m in re.finditer(r'\[[Aa]dded @@NOW@@[^\]]*\]', l):
        print('line', i + 1, 'section', sec, '|', l[max(0, m.start() - 110):m.start()].replace('\n', ' '), '【', m.group(0)[:230], '】')
r = open('/home/agent3/lean/lift-check/even/round20/r866/result.final.md', encoding='utf-8').read().split('\n')[238]
k = r.find('P86′'); print('\nr866:239 …', r[max(0, k - 200):k + 120])
