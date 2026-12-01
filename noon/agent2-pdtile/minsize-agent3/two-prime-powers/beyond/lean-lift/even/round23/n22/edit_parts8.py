"""N22: last touch-ups of the clause-by-clause summary."""
def rep(fn, pairs):
    s = open(fn).read()
    for a, b in pairs:
        if s.count(b) == 1 and (s.count(a) == 0 or a in b): continue
        assert s.count(a) == 1, (fn, a[:60], s.count(a))
        s = s.replace(a, b)
    open(fn, 'w').write(s)
rep('part3b.md', [
 ("3898 (Remark D): ASSERTED by `testd22.py`; probed by 3432.", "3898 (Remark D): ASSERTED by `testd22.py`; probed by 3848 (C15, asserted in `craft22c.py`)."),
 ("(the largest value met is in the lines of (3), \"not heavy\").", "(the largest value met there is in the lines of (3), \"not heavy\"; a built multiset has 4614: C12)."),
 ("(b): ASSERTED for every heavy multiset of (3), each list with its number; only 8206 is met;", "(b): ASSERTED for every heavy multiset of (3), each list with its number; 8206, 7714 and 7682 are met (the run `top7`);"),
])
print('summary touched up')
