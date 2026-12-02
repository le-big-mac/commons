"""one-off edit of lib3.py: keep the forms of (multiset, divisor) in a table (the tests ask for the same forms many times)"""
s = open('lib3.py').read()
old = '''    F = forms(list(U), d)
    return not np.any(F @ np.asarray(eta, dtype=np.int64))'''
new = '''    key = (tuple(U), d)
    F = _FORMS.get(key)
    if F is None:
        if len(_FORMS) > 4000: _FORMS.clear()
        F = _FORMS[key] = forms(list(U), d)
    return not np.any(F @ np.asarray(eta, dtype=np.int64))'''
assert old in s
s = s.replace(old, new).replace("def signs_of(s, m):", "_FORMS = {}\n\ndef signs_of(s, m):")
open('lib3.py', 'w').write(s)
