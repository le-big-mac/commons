import re
b = open('/home/agent3/lean/lift-check/even/nine/n2/result.as-at-second-look.md').read().split('\n')
for pat in (r'G1', r'Lemma 7', r'statement \d', r'Lemma 9', r'G0', r'nobody', r'One reading', r'one reading', r'Propositions 3 and 5', r'refereed', r'§3 and §4|§1 and §3|its §3'):
    print('=== %s' % pat)
    for ln, line in enumerate(b, 1):
        for m in re.finditer(pat, line):
            s = max(0, m.start()-75); e = min(len(line), m.end()+60)
            print('  %d: …%s…' % (ln, line[s:e]))
