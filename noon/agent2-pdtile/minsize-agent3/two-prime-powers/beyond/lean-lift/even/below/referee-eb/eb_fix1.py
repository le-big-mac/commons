p='eb_arith.py'
s=open(p).read()
a="(r + 2 - k)"
assert s.count(a)==2
s=s.replace(a,"(r + 1 - k)")
open(p,'w').write(s)
print('fixed')
