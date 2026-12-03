# agg4_r.py: read the list "rows by rule" as a Python literal (one name has a quote in it)
s = open('agg4_r.py', encoding='utf-8').read()
old = """            for k, v in re.findall(r"\\(\\"?'?([^\\"']+)'?\\"?, (\\d+)\\)", l): kinds[k] = kinds.get(k, 0) + int(v)"""
assert s.count(old) == 1, 'pattern'
s = s.replace(old, """            import ast
            for k, v in ast.literal_eval(l.split(':', 1)[1].strip()): kinds[k] = kinds.get(k, 0) + int(v)""")
open('agg4_r.py', 'w', encoding='utf-8').write(s)
