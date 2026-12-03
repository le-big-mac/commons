# every decimal with four or more places of the text (or of the author's account): is it in one of MY outputs?
# those that are not are listed with their place, and looked up in the author's outputs.
import sys, re, glob
src = sys.argv[1]
txt = open(src, encoding='utf-8').read()
mine = ''
for fn in sorted(glob.glob('/home/agent3/lean/lift-check/even/below/referee-l2ac/*.out')) + \
        sorted(glob.glob('/home/agent3/lean/lift-check/even/below/referee-l2ac/*.json')):
    mine += open(fn, encoding='utf-8').read() + '\n'
theirs = ''
for fn in sorted(glob.glob('/home/agent3/lean/lift-check/even/below/l2a/*.out')):
    theirs += open(fn, encoding='utf-8').read() + '\n'
pat = re.compile(r'(?<![\d.])\d+\.\d{4,}(?!\d)')
toks = {}
for mo in pat.finditer(txt):
    toks.setdefault(mo.group(0), []).append(mo.start())
nf = []
for t, pos in sorted(toks.items()):
    if t not in mine:
        nf.append((t, pos))
print(src.split('/')[-1], ': decimals with four or more places:', len(toks), 'different; in my outputs:', len(toks) - len(nf),
      '; not in my outputs:', len(nf))
for t, pos in nf:
    p = pos[0]
    ctx = txt[max(0, p - 70):p + len(t) + 40].replace('\n', ' ')
    print('  %-12s in the author\'s outputs: %-5s  | %s' % (t, t in theirs, ctx))
