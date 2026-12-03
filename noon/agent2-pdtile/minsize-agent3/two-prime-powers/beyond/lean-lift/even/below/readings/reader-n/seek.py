"""seek.py [-c N] [-m K] FILE... -- PHRASE...   : count places of each phrase in each file, line breaks taken out; show K contexts of N chars."""
import io, sys, re
a = sys.argv[1:]
ctx, mx = 160, 2
while a and a[0] in ('-c', '-m'):
    if a[0] == '-c': ctx = int(a[1])
    else: mx = int(a[1])
    a = a[2:]
i = a.index('--'); files, phrases = a[:i], a[i + 1:]
for f in files:
    t = re.sub(r'\s+', ' ', io.open(f, encoding='utf-8').read())
    short = '/'.join(f.split('/')[-2:])
    for p in phrases:
        ps = [m.start() for m in re.finditer(re.escape(p), t)]
        print('%s | "%s": %d' % (short, p, len(ps)))
        for s in ps[:mx]:
            print('      …' + t[max(0, s - ctx):s + len(p) + ctx] + '…')
