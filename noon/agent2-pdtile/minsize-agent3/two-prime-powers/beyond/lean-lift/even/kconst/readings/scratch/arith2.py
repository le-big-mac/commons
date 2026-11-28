from decimal import Decimal, getcontext
getcontext().prec = 30
pi = Decimal("3.14159265358979323846264338327950288")
s = (Decimal(2)/pi).sqrt()
print("sqrt(2/pi)*86549/131072 =", s*Decimal(86549)/Decimal(131072))
print("sqrt(2/pi)*337/512 =", s*Decimal(337)/Decimal(512))
print("1+1/6+0.267958-287/1536 =", Decimal(1)+Decimal(1)/Decimal(6)+Decimal("0.267958")-Decimal(287)/Decimal(1536))
print("2*0.9966 =", 2*Decimal("0.9966"), " sqrt(2/pi)*1.248953*2 =", 2*s*Decimal("1.248953"))
