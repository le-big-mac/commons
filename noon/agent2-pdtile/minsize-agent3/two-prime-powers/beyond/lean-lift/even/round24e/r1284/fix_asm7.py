s = open('assemble.py').read()
old = "values = dict(METLIST="
assert s.count(old) == 1
new = '''assert re.search(r'^\\(k\\).*case C3 X=\\(6, 4, 2\\) \\(iii\\) level >= j_Y, Y=\\(4, 2, 2\\), its bound 10896 \\(MET\\)', named, flags=re.M)
assert re.search(r'^\\(a\\).*case C3 X=\\(8, 2, 2\\) \\(iii\\) level >= j_Y, Y=\\(4, 2, 2\\), its bound 10988 \\(MET\\)', named, flags=re.M)
assert re.search(r'^\\(e\\).*case C2 Y=\\(4, 2, 2\\), its bound 11152 \\(below\\)', named, flags=re.M)
assert knownwt == '7504' and knownpi == '10896'
'''
open('assemble.py', 'w').write(s.replace(old, new + old))
