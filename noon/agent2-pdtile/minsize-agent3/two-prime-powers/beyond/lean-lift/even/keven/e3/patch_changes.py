s = open('referee_changes.py').read()


def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:60])
    s = s.replace(old, new)


rep('status_par = ("**After the referee (28 November 2026; changes made " + when + ").** One fresh instance, briefed to assume that the text is wrong, refereed the text as returned "',
    'status_par = ("**After the referee.** On 28 November 2026 one fresh instance, briefed to assume that the text is wrong, refereed the text as returned "')
rep('"Its six required changes are made; its lead', '"Its six required changes are made (" + when + "); its lead')
rep('\'a new paragraph, "**After the referee (28 November 2026; …)**": the referee\\\'s verdict and what it did not read, in its words, and where the changes are\'',
    '\'a new paragraph, "**After the referee.** …": the referee\\\'s verdict and what it did not read, in its words, and where the changes are\'')
rep('the only change that touches what a statement means is the definition of the hybrid (change 13), which the referee required.',
    'the only change that touches what a statement means is the definition of the hybrid (change HYBRIDNO), which the referee required.')
rep("a += '\\n'.join(sec11) + '\\n'",
    "hyb = [i for i, c in enumerate(changes, 1) if c[1].startswith('§6, definition')][0]\na += ('\\n'.join(sec11) + '\\n').replace('change HYBRIDNO', 'change ' + str(hyb))")
open('referee_changes.py', 'w').write(s)
print('patched')
