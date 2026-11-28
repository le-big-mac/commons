# second look: word-level differences between the text as returned and the text as it stands, with a little context
import difflib, sys
A = open('/home/agent3/lean/lift-check/even/kodd3/t/result.as-returned.md').read().split('\n')
B = open('/home/agent3/lean/lift-check/even/kodd3/t/result.md').read().split('\n')
sm = difflib.SequenceMatcher(None, A, B, autojunk=False)
CTX = 7
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == 'equal': continue
    print(f"=== {tag}: old lines {i1+1}..{i2} -> new lines {j1+1}..{j2}")
    if tag == 'replace' and (i2 - i1) == (j2 - j1):
        for k in range(i2 - i1):
            a = A[i1 + k].split(' '); b = B[j1 + k].split(' ')
            s2 = difflib.SequenceMatcher(None, a, b, autojunk=False)
            for t, a1, a2, b1, b2 in s2.get_opcodes():
                if t == 'equal': continue
                pre = ' '.join(a[max(0, a1 - CTX):a1]); post = ' '.join(a[a2:a2 + CTX])
                print(f"  [old line {i1+k+1} / new {j1+k+1}] …{pre} [-{' '.join(a[a1:a2])}-] {{+{' '.join(b[b1:b2])}+}} {post}…")
    else:
        for k in range(i1, i2): print(f"  - (old {k+1}) {A[k][:300]}{' …' if len(A[k]) > 300 else ''}")
        for k in range(j1, j2): print(f"  + (new {k+1}) {B[k][:300]}{' …' if len(B[k]) > 300 else ''}")
