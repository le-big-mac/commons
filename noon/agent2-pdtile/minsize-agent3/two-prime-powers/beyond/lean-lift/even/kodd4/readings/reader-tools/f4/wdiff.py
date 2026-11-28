import sys, difflib
a = open(sys.argv[1], encoding='utf-8').read().split('\n')
b = open(sys.argv[2], encoding='utf-8').read().split('\n')
ctx = int(sys.argv[3]) if len(sys.argv) > 3 else 300
sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
n = 0
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == 'equal': continue
    if tag == 'replace' and i2 - i1 == j2 - j1:
        for k in range(i2 - i1):
            x, y = a[i1 + k], b[j1 + k]
            s2 = difflib.SequenceMatcher(None, x, y, autojunk=False)
            for t, p1, p2, q1, q2 in s2.get_opcodes():
                if t == 'equal': continue
                n += 1
                print(f"=== change {n}: old line {i1+k+1}, new line {j1+k+1}, {t}")
                print("  BEFORE-CONTEXT: …" + x[max(0, p1 - ctx):p1])
                print("  OLD: [" + x[p1:p2] + "]")
                print("  NEW: [" + y[q1:q2] + "]")
                print("  AFTER-CONTEXT: " + x[p2:p2 + 200] + "…")
    else:
        n += 1
        print(f"=== change {n}: {tag} old {i1+1}-{i2}, new {j1+1}-{j2} ({j2-j1} new lines, {i2-i1} old lines)")
        if j2 - j1 < 6:
            for l in b[j1:j2]: print("  NEW LINE: " + l)
