"""one-off: two lines of part 8 (the name of the error file; the referee's remark of its section 5 on |R| = 512)"""
def sub(path, pairs):
    s = open(path, encoding='utf-8').read()
    for old, new in pairs:
        assert s.count(old) == 1, (path, old[:70], s.count(old))
    for old, new in pairs: s = s.replace(old, new)
    open(path, 'w', encoding='utf-8').write(s)
sub('result.src.3.md', [
 ('the chain began between the time of `chain1.sh` and that of its first error file;', 'the chain began between the time of `chain1.sh` and that of `kmax.err`, about eighteen minutes before its end;'),
 ('- Section 2.3 (the term 2): **taken**: Lemma S⁺ (Statement 15).', '- Its remark in section 5 on the map\'s item (4) ("|R| = 512 forces A to be (4,4,4,2,2,2,2), Z in one class and Y = A ∩ that class", "mine, unread"): **contained** in Lemma W7 for B one full group at 7 (one laying only has W = 512) and in "who has 500818" of Statement 14; not written as a statement of its own.\n- Section 2.3 (the term 2): **taken**: Lemma S⁺ (Statement 15).'),
])
print('ok')
