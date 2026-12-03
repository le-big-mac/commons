import re, sys, argparse, glob
ap = argparse.ArgumentParser()
ap.add_argument('--ctx', type=int, default=200)
ap.add_argument('--after', type=int, default=-1)
ap.add_argument('--max', type=int, default=5)
ap.add_argument('--lit', action='store_true')
ap.add_argument('--ic', action='store_true')
ap.add_argument('pattern')
ap.add_argument('files', nargs='+')
a = ap.parse_args()
pat = re.escape(a.pattern) if a.lit else a.pattern
rx = re.compile(pat, re.I if a.ic else 0)
after = a.ctx if a.after < 0 else a.after
for spec in a.files:
    fl = sorted(glob.glob(spec)) or [spec]
    for f in fl:
        try:
            t = open(f, encoding='utf-8').read()
        except Exception as e:
            print('!!', f, e); continue
        t = re.sub(r'\s*\n\s*', ' ', t)
        ms = list(rx.finditer(t))
        print('## %s: %d' % (f.split('/even/below/')[-1] if '/even/below/' in f else f, len(ms)))
        for m in ms[:a.max]:
            s = max(0, m.start() - a.ctx); e = min(len(t), m.end() + after)
            print('   @%d: …%s…' % (m.start(), t[s:e]))
