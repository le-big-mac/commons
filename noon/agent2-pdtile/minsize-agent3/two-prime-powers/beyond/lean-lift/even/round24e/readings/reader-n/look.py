"""look.py FILE WIDTH PATTERN...  : every place of each pattern (a regular expression) in the file, read with the line
breaks kept as ' ⏎ ' so that wrapped phrases are found; prints the count and each hit with WIDTH characters around."""
import sys, re
fn = sys.argv[1]; width = int(sys.argv[2])
raw = open(fn, encoding='utf-8').read()
txt = raw.replace('\n', ' ⏎ ')
for pat in sys.argv[3:]:
    hits = list(re.finditer(pat, txt))
    print('=== %r in %s: %d places' % (pat, fn.split('/even/')[-1], len(hits)))
    for h in hits[:int(40)]:
        a = max(0, h.start() - width); b = min(len(txt), h.end() + width)
        line = raw.count('\n', 0, len(raw[:0]))  # unused
        ln = txt.count('⏎', 0, h.start()) + 1
        print('  [line %d] …%s…' % (ln, txt[a:b]))
