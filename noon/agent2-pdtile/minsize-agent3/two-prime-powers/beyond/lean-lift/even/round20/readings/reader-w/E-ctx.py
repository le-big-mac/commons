import sys, re
path, width = sys.argv[1], int(sys.argv[2]); pats = sys.argv[3:]
for i, line in enumerate(open(path, encoding='utf-8'), 1):
    for p in pats:
        for m in re.finditer(re.escape(p), line):
            a = max(0, m.start() - width); b = min(len(line), m.end() + width)
            print('%d [%s]: …%s…' % (i, p, line[a:b].replace('\n', ' ')))
