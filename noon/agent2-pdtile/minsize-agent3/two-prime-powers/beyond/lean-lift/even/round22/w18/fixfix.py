s = open('fix8.py', encoding='utf-8').read()
old = """assert '"**' not in s.replace('"**Second', ''), [m.start() for m in re.finditer(r'"\\*\\*', s)]"""
assert s.count(old) == 1
s = s.replace(old, """assert '"**' not in s.replace('"**and at most', ''), [m.start() for m in re.finditer(r'"\\*\\*', s)]""")
open('fix8.py', 'w', encoding='utf-8').write(s)
