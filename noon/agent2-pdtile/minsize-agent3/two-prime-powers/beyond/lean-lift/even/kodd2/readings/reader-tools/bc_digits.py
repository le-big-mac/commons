from decimal import Decimal, getcontext, ROUND_HALF_EVEN
getcontext().prec = 60
lo = Decimal('0.660887260980332245939973'); hi = Decimal('0.660887260980332245940468')
print('length of the enclosure with the primes up to 73:', hi - lo)
s, t = str(lo)[2:], str(hi)[2:]
k = 0
while s[k] == t[k]: k += 1
print('decimal digits common to both ends:', k, s[:k])
for n in (19, 20, 21):
    q = Decimal(1).scaleb(-n)
    print(n, 'places, rounded:', lo.quantize(q, ROUND_HALF_EVEN), hi.quantize(q, ROUND_HALF_EVEN))
U = (Decimal('0.66088729718573642549'), Decimal('0.66088729718573642694'))
print('U_inf - c* between', U[0] - hi, 'and', U[1] - lo)
print('3.4155e-8 + 2.05e-9 =', Decimal('3.4155e-8') + Decimal('2.05e-9'))
print('0.6608872972 - 0.6608872609 =', Decimal('0.6608872972') - Decimal('0.6608872609'))
print('3/8 + (3/2)(X-1), X=1.163034699386670122774:', Decimal(3)/8 + Decimal(3)/2*(Decimal('1.163034699386670122774')-1))
