import re, sys
pat = re.compile(sys.argv[1]); b = int(sys.argv[2]); a = int(sys.argv[3])
for f in sys.argv[4:]:
    t = open(f, encoding='utf-8').read(); hits = list(pat.finditer(t))
    print('=== %s: %d hits' % (f.split('/')[-1], len(hits)))
    for m in hits:
        ln = t.count('\n', 0, m.start()) + 1
        print('  L%d: …%s…' % (ln, t[max(0, m.start() - b): m.end() + a].replace('\n', ' ⏎ ')))
