"""w_ctx.py PATTERN BEFORE AFTER FILE... : print each regex match with context (chars), with line number."""
import re, sys
pat = re.compile(sys.argv[1]); b = int(sys.argv[2]); a = int(sys.argv[3])
for f in sys.argv[4:]:
    t = open(f, encoding='utf-8').read()
    hits = list(pat.finditer(t))
    print('=== %s: %d hits' % (f.replace('/home/agent3/lean/lift-check/even/', ''), len(hits)))
    for m in hits:
        ln = t.count('\n', 0, m.start()) + 1
        s = t[max(0, m.start() - b): m.end() + a].replace('\n', ' ⏎ ')
        print('  L%d: …%s…' % (ln, s))
