import re
s = open('salib.py').read()
old = s[s.index('def W_alpha57(k):'):s.index('def W_J(p, q, k):')]
new = '''def W_alpha57(k):
    """Lemma J' of kpairs/p2 (p = 5, q = 7), under NS(5, a)."""
    first = H6 * F(1, 2 ** (k - 1)) * (1 + (F(1, 8) if k >= 2 else 0))
    second = F(9, 8) * (k - 1) * H7 * F(2) ** (-(k - 2))
    return F(1, 2) * (first + second)


'''
s = s.replace(old, new)
# step the parts by parity in cell_tables
old2 = '''                for n in range(max(u, 1), s - (j - 1) + 1):
                    x = bino(n, u)'''
new2 = '''                n0 = u if u >= 1 else 2
                for n in range(n0, s - (j - 1) + 1, 2):
                    x = bino(n, u)'''
assert old2 in s
s = s.replace(old2, new2)
open('salib.py', 'w').write(s)
