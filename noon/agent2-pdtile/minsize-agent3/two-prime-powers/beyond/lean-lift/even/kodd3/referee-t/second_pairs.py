# second look: word-level differences between chosen pairs of lines (old line number, new line number)
import difflib, sys
A = open('/home/agent3/lean/lift-check/even/kodd3/t/result.as-returned.md').read().split('\n')
B = open('/home/agent3/lean/lift-check/even/kodd3/t/result.md').read().split('\n')
CTX = 6
for arg in sys.argv[1:]:
    i, j = map(int, arg.split(':'))
    a = A[i - 1].split(' '); b = B[j - 1].split(' ')
    print(f"=== old line {i} ({len(a)} words) against new line {j} ({len(b)} words)")
    s2 = difflib.SequenceMatcher(None, a, b, autojunk=False)
    n = 0
    for t, a1, a2, b1, b2 in s2.get_opcodes():
        if t == 'equal': continue
        n += 1
        pre = ' '.join(a[max(0, a1 - CTX):a1]); post = ' '.join(a[a2:a2 + CTX])
        print(f"   …{pre} [-{' '.join(a[a1:a2])}-] {{+{' '.join(b[b1:b2])}+}} {post}…")
    if n == 0: print("   identical")
