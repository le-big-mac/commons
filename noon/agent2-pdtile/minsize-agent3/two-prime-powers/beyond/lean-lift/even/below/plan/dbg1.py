# looks into the term II' of the row (m-20,10,10): which of the pieces of S' is large
import sys
sys.argv = ['rulesrun3.py', '100', 'nu:0.025:text+D']
exec(open('rulesrun3.py').read())
x, y, z = 80, 10, 10
tX = NP[x + y] * NP[x + z] // 2; tY = NP[x + y] * NP[y + z] // 2; tZ = NP[x + z] * NP[y + z] // 2
uX = min(tX, NP[x + y] * Mr[z], NP[x + z] * Mr[y])
uY = min(tY, NP[x + y] * Mr[z], NP[y + z] * Mr[x])
uZ = min(tZ, NP[x + z] * Mr[y], NP[y + z] * Mr[x])
dd = min(tX, tY, tZ, NP[x + y] * 2 ** z, NP[x + z] * 2 ** y, NP[y + z] * 2 ** x)
Zm = float(Zr[100])
print("row (80,10,10), units of Z(100): tX %.4g tY %.4g tZ %.4g uX %.4g uY %.4g uZ %.4g D %.4g  S' %.4g" % (tX/Zm, tY/Zm, tZ/Zm, uX/Zm, uY/Zm, uZ/Zm, dd/Zm, S_prime(x, y, z)/Zm))
print("pieces of D: NP(x+y)*2^z %.4g, NP(y+z)*2^x %.4g" % (NP[x+y]*2**z/Zm, NP[y+z]*2**x/Zm))
print("NP(20) =", NP[20], " NP(90)/Z(90) = %.4f" % (NP[90]/Zr[90]))
