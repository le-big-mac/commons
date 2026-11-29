import io
def patch(name, pairs):
    s = io.open(name, encoding='utf-8').read()
    for old, new in pairs:
        assert s.count(old) == 1, (name, s.count(old), old[:50])
        s = s.replace(old, new)
    io.open(name, 'w', encoding='utf-8').write(s)
patch('p7.md', [("it gave each statement of part 2 the verdict \"checked, holds\", with \"holds with the repair\" for the claim on B° in Theorem 7 (c) and for Theorem 7 (e), and \"with G-3 and G-4 to be stated\" for Theorem 8; and it found the case lists complete.",
 "it gave each statement of part 2 the verdict \"checked, holds\" (Theorem 6: \"given G1, G2, G3\"; Theorem 8: \"given G1–G3 and List I, with G-3 and G-4 to be stated\"), except \"holds with the repair\" for the claim on B° in Theorem 7 (c) and for Theorem 7 (e); and it found the case lists it checked complete (among them the one of Theorem 7 (b)).")])
patch('p456.md', [("and `test_heavy.py`, which asserts \"exactly 20, equal to bad at 5^j\" on deep trees.",
 "and `test_heavy.py`, which asserts \"exactly 20, equal to bad at 5^j\" on deep trees. The reading instance, by its report, found this case list complete.")])
print('ok')
