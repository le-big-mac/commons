from mpmath import mp, iv, mpf
mp.dps = 60
iv.dps = 60
lo = iv.mpf('0.660887260980332245939973')
hi = iv.mpf('0.660887260980332245940468')
c = iv.mpf(['0.660887260980332245939973','0.660887260980332245940468'])
r = iv.sqrt(2/iv.pi)*c
print(r)
print(iv.sqrt(2/iv.pi))
