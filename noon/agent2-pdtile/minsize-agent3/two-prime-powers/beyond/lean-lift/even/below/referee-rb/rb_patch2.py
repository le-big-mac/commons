# adds per-size keys for |N(B)| against U(m) (odd m) and |N'(B)| against the same sum (even m); nothing else
s = open('rbcount.py').read()
a = "        st.rec('odd m: |N(B)| against U(m) (Statement 3)', nN, Utab[m], info)\n"
assert s.count(a) == 1
s = s.replace(a, a + "        st.rec('odd m = %2d: |N(B)| against U(m)' % m, nN, Utab[m], info)\n")
b = "        st.rec(\"even m: |N'(B)| against NP(m) of the Given\", cnt(Nset & ~F0), NPv[m], info)\n"
assert s.count(b) == 1
s = s.replace(b, b + "        st.rec(\"even m = %2d: |N'(B)| against the same sum at even m (Remark to Statement 3)\" % m, cnt(Nset & ~F0), U_even(m), info)\n")
open('rbcount.py', 'w').write(s)
print('patched 2')
