"""w-find.py CONTEXT PATTERN FILE...  : print each match of the Python regex PATTERN with CONTEXT characters
before and after it, with the line number; -l N limits matches per file via env W_MAX (default 12)."""
import os, re, sys
ctx = int(sys.argv[1]); pat = re.compile(sys.argv[2]); mx = int(os.environ.get('W_MAX', '12'))
for f in sys.argv[3:]:
    try:
        s = open(os.path.expanduser(f), encoding='utf-8').read()
    except Exception as e:
        print('==', f, 'CANNOT READ', e); continue
    ms = list(pat.finditer(s))
    print('==', f, len(ms), 'matches')
    for m in ms[:mx]:
        a = max(0, m.start() - ctx); b = min(len(s), m.end() + ctx)
        line = s.count('\n', 0, m.start()) + 1
        print('  [line %d] …%s…' % (line, s[a:b].replace('\n', ' ⏎ ')))
