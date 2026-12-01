import io
s = open('alone.py', encoding='utf-8').read()
old = """    tab = {}
    for line in open(path, encoding='utf-8'):
        if not line.startswith('| ('):
            continue
"""
new = """    tab = {}
    on = False
    for line in open(path, encoding='utf-8'):
        if line.startswith('**Theorem A18 (the table)') or line.startswith('**Theorem A14.**'):
            on = True
        if on and line.startswith('So ') and tab:
            break
        if not on or not line.startswith('| ('):
            continue
"""
assert s.count(old) == 1
open('alone.py', 'w', encoding='utf-8').write(s.replace(old, new))
