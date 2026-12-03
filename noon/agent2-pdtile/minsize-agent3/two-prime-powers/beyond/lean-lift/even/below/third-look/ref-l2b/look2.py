# Look-ups in the referees' first reports, the as-returned text, the coordinator's message, the author's programs (read, not run).
import re, sys
B = '/home/agent3/lean/lift-check/even/below/'
def norm(s):
    return re.sub(r'\s+', ' ', s).strip()
def rd(p):
    return norm(open(B + p, encoding='utf-8').read())
def show(name, t, q, w=230, mx=5, rx=False):
    k = 0
    for m in re.finditer(q if rx else re.escape(q), t):
        k += 1
        if k <= mx:
            print('   [%s #%d] …%s…' % (name, k, t[max(0, m.start() - w):min(len(t), m.end() + w)]))
    print('   -> %r in %s: %d' % (q, name, k))
a1, c1, b1 = rd('report-referee-l2ba.md'), rd('report-referee-l2bc.md'), rd('report-referee-l2bb.md')
print('== l2ba first report')
for q in ['1591044', '5004', '5932381', 'differ', 'twelve', '1602', 'derive', 'even ones']:
    show('l2ba-1', a1, q)
print('== l2bc first report')
for q in ['3216', '100001', 'twelve', '12 sizes', 'derive', '601 to 700', 'only the odd', 'family function']:
    show('l2bc-1', c1, q)
print('== the text as returned: "even ones", "does not print"')
ret = rd('l2b/result.as-returned.md')
for q in ['even ones', 'does not print', 'does not name']:
    show('as-returned', ret, q)
print('== the coordinator\'s message for the last replacements: minutes')
msg = rd('message-l2b-last.txt')
for q in [r'minutes', r'\b(8|11|12) ']:
    show('message', msg, q, 160, 8, True)
print('== the final text: stems')
fin = rd('l2b/result.final.md')
for q in ['transferred lemma', 'even ones', 'contradict', 'three ratios are the largest', 'Tested on 601 to 660 only', 'together with (P1) and (P2)', 'does not name', '(a) and (b)', 'tend to']:
    show('final', fin, q, 120, 6)
print('== revise_l2b.py and final_l2b.py: the asserting function')
for p in ['l2b/revise_l2b.py', 'l2b/final_l2b.py']:
    src = open(B + p, encoding='utf-8').read()
    defs = re.findall(r'^def (\w+)\(', src, flags=re.M)
    print(p, 'functions:', defs)
    for d in defs:
        calls = len(re.findall(r'(?<!def )\b' + d + r'\(', src))
        print('    calls of %s(: %d' % (d, calls))
    for m in re.finditer(r'^for .*:\n(?:[ \t]+.*\n)+', src, flags=re.M):
        blk = m.group(0)
        if len(blk) < 600:
            print('    loop:', blk.replace('\n', ' | ')[:500])
