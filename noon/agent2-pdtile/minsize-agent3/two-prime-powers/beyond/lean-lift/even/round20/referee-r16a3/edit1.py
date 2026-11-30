# one-off edit of my own rc20.py: cache the sums of signs by the positions
p = 'rc20.py'
s = open(p).read()
old = '''def sigma(m, elems):
    """sum of the signs on the elements (positions) elems, for every signing index"""
    idx = np.arange(1 << m, dtype=np.int64)'''
new = '''_sgm = {}
def sigma(m, elems):
    """sum of the signs on the elements (positions) elems, for every signing index (cached)"""
    key = (m, tuple(sorted(elems)))
    if key not in _sgm:
        if len(_sgm) > 400:
            _sgm.clear()
        _sgm[key] = _sigma(m, list(key[1]))
    return _sgm[key]

def _sigma(m, elems):
    idx = np.arange(1 << m, dtype=np.int64)'''
assert s.count(old) == 1
open(p, 'w').write(s.replace(old, new))
print("edited", p)
