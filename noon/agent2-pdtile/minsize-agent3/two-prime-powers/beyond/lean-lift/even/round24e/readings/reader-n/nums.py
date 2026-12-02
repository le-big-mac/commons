"""nums.py FILE LO HI [WIDTH]: every integer of the file between LO and HI (and between LO+2704156 and HI+2704156),
with the number of its places and the text around its first two places."""
import sys, re
fn = sys.argv[1]; lo = int(sys.argv[2]); hi = int(sys.argv[3]); width = int(sys.argv[4]) if len(sys.argv) > 4 else 110
txt = open(fn, encoding='utf-8').read().replace('\n', ' ⏎ ')
S0 = 2704156
found = {}
for h in re.finditer(r'(?<![\d.])\d{6,7}(?![\d])', txt):
    v = int(h.group())
    if lo <= v <= hi or lo + S0 <= v <= hi + S0:
        found.setdefault(v, []).append(h.start())
print('=== %s: numbers in [%d, %d] and the same plus %d' % (fn.split('/even/')[-1], lo, hi, S0))
for v in sorted(found, key=lambda v: (v if v < S0 else v - S0)):
    ps = found[v]
    out = v if v < S0 else v - S0
    print('%8d (outside sum 0: %6d) %3d places' % (v, out, len(ps)))
    for p in ps[:2]:
        print('      …%s…' % txt[max(0, p - width):p + width + 7])
