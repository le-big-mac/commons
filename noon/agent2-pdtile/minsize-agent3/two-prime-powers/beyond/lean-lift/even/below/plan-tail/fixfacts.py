# fixfacts.py : facts.py stopped where a share never rises (max of nothing); give those maxima a default and print parts 3 and 4 only.
p = 'facts.py'
s = open(p).read()
s = s.replace("if float(od[m][5]) > float(od[oms[i - 1]][5]))", "if float(od[m][5]) > float(od[oms[i - 1]][5])), default=0)")
s = s.replace("if float(od[m][9]) > float(od[oms[i - 1]][9]))", "if float(od[m][9]) > float(od[oms[i - 1]][9])), default=0)")
a = s.index("print('(1) exact X(m)")
b = s.index("print('(3) from where on")
open('facts2.py', 'w').write(s[:a] + s[b:])
print('RESULT facts2.py written (parts 3 and 4)')
