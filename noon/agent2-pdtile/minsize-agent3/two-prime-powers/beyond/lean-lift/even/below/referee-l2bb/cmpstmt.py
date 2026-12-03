import re,sys
def para(path, start):
    for l in open(path, encoding='utf-8').read().split('\n'):
        if l.startswith(start):
            yield l
A='/home/agent3/lean/lift-check/even/below/t200/result.as-returned.md'
F='/home/agent3/lean/lift-check/even/below/t200/result.final.md'
for start in ('Let n be odd. **(a)** For every even m with 26 ≤ m ≤ 200 every multiset of m elements of Z_n has at most X°', 'and X°(m)²·m < 4^m', '**(c)** The recursion is that of', '- *below 18:*', '- *odd r, 19', '- *even m, 18'):
    a=list(para(A,start)); f=list(para(F,start))
    print(repr(start[:50]), 'as returned:', len(a), 'final:', len(f), 'equal:', a==f)
    if a!=f and a and f:
        import difflib
        sm=difflib.SequenceMatcher(None,a[0],f[0])
        for tag,i1,i2,j1,j2 in sm.get_opcodes():
            if tag!='equal':
                print('   ',tag,'| returned:',repr(a[0][max(0,i1-60):i2+60]),'| final:',repr(f[0][max(0,j1-60):j2+60]))
