"""ctxfind.py PATTERN BEFORE AFTER [--own] [--max N] FILE...  : print each match of the regular expression with
BEFORE and AFTER characters of context, white space folded.  --own: only the text from the heading
'## Report (' on (the instance's own words).  Reads only; writes nothing."""
import re, sys
a = sys.argv[1:]
pat = re.compile(a[0], re.I); before = int(a[1]); after = int(a[2]); rest = a[3:]
own = False; mx = 8
files = []
i = 0
while i < len(rest):
    if rest[i] == '--own': own = True
    elif rest[i] == '--max': mx = int(rest[i + 1]); i += 1
    else: files.append(rest[i])
    i += 1
for f in files:
    t = open(f, encoding='utf-8').read()
    if own:
        k = t.find('## Report ('); t = t[k:] if k >= 0 else t
    t = re.sub(r'\s+', ' ', t)
    ms = list(pat.finditer(t))
    name = '/'.join(f.split('/')[-2:])
    print('=== %s: %d match(es)' % (name, len(ms)))
    for m in ms[:mx]:
        s = max(0, m.start() - before); e = min(len(t), m.end() + after)
        print('  @%d: …%s[[%s]]%s…' % (m.start(), t[s:m.start()], m.group(0), t[m.end():e]))
