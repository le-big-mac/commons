# tbgrep.py : print, for given stems, every place in the given files with context (line breaks taken out)
import sys, re
ctx = int(sys.argv[1])
stems = sys.argv[2].split('|')
for path in sys.argv[3:]:
    s = open(path, encoding='utf-8').read()
    flat = s.replace('\n', ' ')
    for st in stems:
        hits = [m.start() for m in re.finditer(re.escape(st), flat)]
        print('### %s : "%s" : %d places' % (path.split('/even/')[-1], st, len(hits)))
        for h in hits:
            line = s.count('\n', 0, h) + 1
            print('  [line %d] …%s…' % (line, flat[max(0, h - ctx):h + ctx]))
