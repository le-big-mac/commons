import re, json, sys
B = '/home/agent3/lean/lift-check/even/below/'
D = '/home/agent3/pq2/rule-drafts/round-sec50/'
def flat(p): return re.sub(r'\s*\n\s*', ' ', open(p, encoding='utf-8').read())
def show(p, pat, ctx=260, after=260, mx=2, lit=True):
    t = flat(p)
    rx = re.compile(re.escape(pat) if lit else pat)
    ms = list(rx.finditer(t))
    print('## %s | %s : %d' % (p.split('/')[-2] + '/' + p.split('/')[-1], pat[:50], len(ms)))
    for m in ms[:mx]:
        print('   …' + t[max(0, m.start()-ctx):m.end()+after] + '…')
show(B + 'plan/plan-below.md', 'by an argument that I can sketch in part', 420, 300)
show(B + 'plan/plan-below.md', 'New is only the spread case.', 420, 200)
show(B + 'report-search.md', 'does not make S1 an easier statement', 420, 120)
for num in ['0.009271', '0.0046355', '1.182175', '0.182174']:
    show(B + 'n1/result.final.md', num, 150, 150, 2)
show(B + 'sb/result.final.md', 'bound for c_h', 200, 200, 2)
