# Second look: Remark X.  The multiset is read from the revised text itself (the line that begins "**Remark X").
import re, sys, time
import rb_cnt as C
text = open('/home/agent3/lean/lift-check/even/round21/t21/result.as-at-second-look.md').read()
line = [l for l in text.split('\n') if l.startswith('**Remark X')]
assert len(line) == 1
m = re.search(r'\[([0-9, ]+)\] on Z_(\d+)', line[0])
B = [int(x) for x in m.group(1).split(',')]
n = int(m.group(2))
assert len(B) == 21
t0 = time.time()
cnt, least, _ = C.count(B, n, check_float=True)
print("Remark X's multiset (read from the revised text): %d elements on Z_%d: %d bad signings (exact rows and floating point agree at every divisor); by the least divisor %s; seconds %.1f" % (len(B), n, cnt, least, time.time() - t0))
for p in (3, 5, 7, 11, 13, 17, 19):
    g = C.level(B, p, 1)
    sizes = sorted((len(v) for sub in g.values() for v in sub.values()), reverse=True)
    print("   classes modulo %d: %s" % (p, sizes))
print("   single structure at 3: %s; at 5: %s; at 7: %s" % tuple(C.single_structure(B, p, n) is not None for p in (3, 5, 7)))
print("   246038 - count = %d" % (246038 - cnt))
