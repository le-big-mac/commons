"""R1084: one-off edit of assemble.py: the two case tables merged into one (each Old must stand exactly once)."""
s = open('assemble.py').read()
i = s.index("    for state, title in ((\"N'(X) empty\""); j = s.index("    met = [(k[0], s[1], s[3])")
new = '''    print('**Case by case, all runs with a table together.** For N′(X) = ∅ the bound is the number of the case; for N′(X) ≠ ∅ it is that number plus 24·|N′(X)| (in (C2) plus 32·|N′(X)|), taken for the pair with the largest count; (C1) and (C3′) have the bound of their formula with the counted |O\\\\*(X)|.'); print()
    print('| case | pairs, N′(X) = ∅ | largest \\\\|Π\\\\| met | bound | met? | pairs, N′(X) ≠ ∅ | largest \\\\|Π\\\\| met | bound |')
    print('|---|---|---|---|---|---|---|---|')
    for c in sorted(set(k[0] for k in stat)):
        a = stat.get((c, "N'(X) empty")); b = stat.get((c, "N'(X) not empty"))
        fa = '%d | %d | %d | %s' % (a[0], a[1], a[2], '**met**' if a[1] == a[2] else 'below') if a else '0 | - | - | -'
        fb = '%d | %d | %d' % (b[0], b[1], b[2]) if b else '0 | - | -'
        print('| %s | %s | %s |' % (c, fa, fb))
    print()
'''
open('assemble.py', 'w').write(s[:i] + new + s[j:])
print('assemble.py edited')
