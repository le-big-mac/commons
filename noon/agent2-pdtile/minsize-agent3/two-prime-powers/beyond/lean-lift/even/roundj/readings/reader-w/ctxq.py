"""For each Q(src, words) / has(src, words) of make_section48.py (read as data by ast, not run): where the words stand
in the source named, how often, and the words around them."""
import ast, os, re, sys
E = os.path.expanduser('~/lean/lift-check/even/'); RD = E + 'roundj/'
def norm(s): return re.sub(r'\s+', ' ', s).replace('**', '').replace('*', '').replace('&gt;', '>').replace('&lt;', '<')
def rd(p): return open(p, encoding='utf-8').read()
def own(t, head):
    k = t.find(head); assert k >= 0, head; return t[k:]
ROLES = ('j18', 'j20', 'j22'); REFS = ('j18a', 'j18b', 'j20a', 'j20b', 'j22a', 'j22b')
SRC = {k: norm(rd(RD + k + '/result.final.md')) for k in ROLES}
for k in REFS:
    SRC[k + '1'] = norm(own(rd(RD + 'report-referee-%s.md' % k), '## Report (the referee)')); SRC[k + '2'] = norm(own(rd(RD + 'report-referee-%s-2.md' % k), '## Report (the referee)'))
SRC['j24'] = norm(rd(E + 'round24e/j24/result.final.md'))
NOTE = rd(os.path.expanduser('~/pq2/rule/beyond-up-sets.md')).split('\n'); HH = [i for i, l in enumerate(NOTE) if re.match(r'## \d+\. ', l)]
def sec(n):
    i = [h for h in HH if NOTE[h].startswith('## %d. ' % n)][0]; j = min([h for h in range(i + 1, len(NOTE)) if NOTE[h].startswith('## ')] + [len(NOTE)]); return norm(' '.join(NOTE[i:j]))
SRC['s47'] = sec(47); SRC['s35'] = sec(35)
SRC['brief'] = norm(rd(RD + 'brief-j-COMMON.md'))
for k in REFS: SRC['rb' + k] = norm(rd(RD + 'brief-referee-%s.md' % k))
for k in ROLES: SRC['m' + k] = norm(rd(RD + 'message-%s-after-referees.txt' % k))
SRC['brief20'] = norm(rd(E + 'round20/brief-rows20-COMMON.md'))
tree = ast.parse(rd(os.path.expanduser('~/pq2/rule-drafts/round-sec48/make_section48.py')))
W = int(sys.argv[1]) if len(sys.argv) > 1 else 350
only = sys.argv[2] if len(sys.argv) > 2 else None
n = 0
for node in ast.walk(tree):
    if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in ('Q', 'has') and len(node.args) == 2:
        a, b = node.args
        if isinstance(a, ast.Constant) and isinstance(b, ast.Constant):
            src, w = a.value, norm(b.value)
            if only and src != only: continue
            t = SRC[src]; c = t.count(w); k = t.find(w); n += 1
            print('#### %s %s line %d | count %d | at %d of %d' % (node.func.id, src, node.lineno, c, k, len(t)))
            print('WORDS: ' + w[:160])
            if k >= 0:
                print('BEFORE: …' + t[max(0, k - W):k]); print('AFTER: ' + t[k + len(w):k + len(w) + W] + '…')
            print()
print(n, 'quotations and has-lines with constant arguments')
