# Search single named files for stems, with the line breaks taken out (wrapped files).
# usage: python -B findstem.py CONTEXT STEM [STEM ...] -- FILE [FILE ...]
import sys, re

args = sys.argv[1:]
ctx = int(args[0])
sep = args.index('--')
stems = args[1:sep]
files = args[sep + 1:]
for f in files:
    try:
        t = open(f, encoding='utf-8', errors='replace').read()
    except OSError as e:
        print('CANNOT OPEN', f, e)
        continue
    t = re.sub(r'\s+', ' ', t)
    for s in stems:
        hits = [m.start() for m in re.finditer(re.escape(s), t)]
        print('== %s | stem %r | hits: %d' % (f, s, len(hits)))
        for h in hits[:6]:
            print('   ...' + t[max(0, h - ctx):h + len(s) + ctx] + '...')
