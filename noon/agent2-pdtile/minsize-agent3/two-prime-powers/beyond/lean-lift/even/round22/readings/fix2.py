import io
f = 'make_section41.py'; s = io.open(f, encoding='utf-8').read()
def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:70]); s = s.replace(a, b)
rep(" (R18a, Theorem R22; \\\"the two pairs\\\" are the two classes of two); every multiset with another first split has at most 836882. Given the texts that the seven name.\")",
    " (R18a, Theorem R22; \\\"the two pairs\\\" are the two classes of two), and only on a modulus that 93555 divides (its Remark R22‴, the third referee's); every multiset with another first split has at most 836882. Given the earlier texts that the seven name.\")")
io.open(f, 'w', encoding='utf-8').write(s); print('done')
