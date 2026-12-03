p = 'given26.py'
s = open(p, encoding='utf-8').read()
old = """    reads = re.findall(r'(Two referees[^.]*?(?:read|briefed)[^.]*\\.)', first)
    assert len(reads) >= 1, name
"""
new = """    reads = [x.strip().strip('*') + '.' for x in first.split('. ') if 'wo referees' in x]
    assert len(reads) >= 1, name
"""
assert s.count(old) == 1
s = s.replace(old, new)
open(p, 'w', encoding='utf-8').write(s)
