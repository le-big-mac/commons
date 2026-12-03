s=open('third.py').read()
old_start=s.index("mn = None\nfor N in range(35, 80, 2):")
old_end=s.index("# ------------------------------------------------------------------ (b)")
new='''# for N(d*) >= 39 nothing is to count: 2(G-1)+P >= G+P-1 = N(d*) >= 39.  For N = 35, 37 the least value over the lists above:
mn = min((v[5], N, P, v[0]) for N in (35, 37) for P, v in patterns_with_N(N).items())
print('least 2(G-1)+P over the patterns without 3 with N(d*) = 35 or 37: %d (N = %d, P = %d, G = %d); for N(d*) >= 39 it is at least N(d*)' % mn)
assert mn[0] == 37
sys.stdout.flush()

'''
s=s[:old_start]+new+s[old_end:]
s=s.replace("print('Z_35, every residue once, all signs +: sum %d, bad at exactly %s' % (35, bad))","print('Z_35, every residue once, all signs +: sum %d, bad at exactly %s' % (35, bad)); sys.stdout.flush()")
open('third.py','w').write(s)
