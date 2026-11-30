"""agent3, 30 November 2026.  List the Old -> New pairs of second-look reports against a frozen text: how often each Old stands,
and which Olds of different pairs share words (one contains the other, or they share a stretch of 25 characters).
Pairs are read in both forms: Old: ``...`` / New: ``...`` (one or more backticks) and Old: ... / New: ... on plain lines.
usage: list_pairs.py FROZEN_TEXT REPORT-2.md [REPORT-2.md ...]"""
import re, sys
def flat(s): return re.sub(r'\s+', ' ', s).strip()
W = flat(open(sys.argv[1], encoding='utf-8').read())
P = []
for rep in sys.argv[2:]:
    t = open(rep, encoding='utf-8').read()
    # cut the message that asked for the look (the saved report carries it at its head)
    k = t.find('## The report'); body = t[k:] if k >= 0 else t
    pat = re.compile(r'Old: (?:(`+)(.*?)\1|([^\n`][^\n]*))[ \t]*(?:\n\s*(?:- )?|\s*→\s*)New: (?:(`+)(.*?)\4|([^\n`][^\n]*))[ \t]*(?:\n|$)', re.S)
    for m in pat.finditer(body):
        old = flat(m.group(2) if m.group(1) else m.group(3)); new = flat(m.group(5) if m.group(4) else m.group(6))
        above = [l for l in body[:m.start()].split('\n') if re.search(r'REQUIRED|OFFERED', l) or re.match(r'\s*(?:- )?\*{0,2}[RO]-?\d+[a-z]?\b', l)]
        line = body[m.start():m.end()].split('\n')[0]
        lab = (above[-1] if above else '?')
        # a pair written on one line carries its own label before "Old:"
        pre = body[body.rfind('\n', 0, m.start()) + 1:m.start()]
        if re.search(r'[RO]-?\d+', pre): lab = pre
        name = re.search(r'[RO]-?\d+[a-z]?', lab); name = name.group(0) if name else '?'
        kind = 'REQUIRED' if 'REQUIRED' in lab else ('OFFERED' if 'OFFERED' in lab else '?')
        if kind == '?':
            sec = [l for l in body[:m.start()].split('\n') if re.match(r'\*\*(REQUIRED|OFFERED)\*\*', l.strip())]
            if sec: kind = 'REQUIRED' if 'REQUIRED' in sec[-1] else 'OFFERED'
        P.append((rep.split('report-referee-')[1][:-3], name, kind, old, new))
def share(a, b):
    if a in b or b in a: return True
    return any(a[i:i + 25] in b for i in range(0, max(1, len(a) - 24), 5))
for i, (r, n, k, old, new) in enumerate(P):
    hits = ['%s %s' % (P[j][0], P[j][1]) for j in range(len(P)) if j != i and share(old, P[j][3])]
    print('%-9s %-5s %-8s | old stands %d | %-70s%s' % (r, n, k, W.count(old), old[:70], ('  ## shares words with ' + ', '.join(hits)) if hits else ''))
print('pairs read: %d; required %d; offered %d; old not exactly once: %d' % (len(P), sum(p[2] == 'REQUIRED' for p in P), sum(p[2] == 'OFFERED' for p in P), sum(W.count(p[3]) != 1 for p in P)))
