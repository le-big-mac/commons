# Lists the number tokens of the new page that do not occur in the old page, and the reverse; counts by kind.
import re, sys
new = open(sys.argv[1], encoding='utf-8').read()
old = open(sys.argv[2], encoding='utf-8').read()
extra = [open(p, encoding='utf-8').read() for p in sys.argv[3:]]
# a token: digits with optional , . : / inside (so 2,048  1.177368  9876481/8388608  06:56 are one token each)
tok = re.compile(r'\d+(?:[.,:/]\d+)*')
def toks(s):
    out = {}
    for m in tok.finditer(s):
        t = m.group(0)
        out.setdefault(t, []).append(m.start())
    return out
tn, to = toks(new), toks(old)
print("number tokens (distinct): new page %d, old page %d" % (len(tn), len(to)))
only_new = sorted(t for t in tn if t not in to)
only_old = sorted(t for t in to if t not in tn)
print("\nIn the new page and not in the old (%d distinct tokens):" % len(only_new))
for t in only_new:
    ctx = []
    for p in tn[t][:2]:
        ctx.append(new[max(0, p-60):p+len(t)+40].replace('\n', ' '))
    where = [i+1 for i, e in enumerate(extra) if re.search(r'(?<![\d.,/:])' + re.escape(t) + r'(?![\d])', e)]
    print("  %-18s x%d  in extra files %s\n      ... %s ..." % (t, len(tn[t]), where, ' ... || ... '.join(ctx)))
print("\nIn the old page and not in the new (%d distinct tokens):" % len(only_old))
print('  ' + '  '.join("%s(x%d)" % (t, len(to[t])) for t in only_old))
