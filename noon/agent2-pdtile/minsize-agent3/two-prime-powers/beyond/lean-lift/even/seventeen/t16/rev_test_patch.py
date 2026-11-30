s = open('t16test.py').read()
old = "    else: ok = ok and r['Np'] <= 118"
new = "    else: ok = ok and r['Np'] <= 96   # after the reports: 96 in place of 118 (Remark N16', the first referee's change 6)"
assert old in s; open('t16test.py', 'w').write(s.replace(old, new))
