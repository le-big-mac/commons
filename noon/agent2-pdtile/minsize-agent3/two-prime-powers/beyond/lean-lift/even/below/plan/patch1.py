# adds the option "+D" to rulesrun.py: for three classes of one parity, the signings of II with three different class
# sums are also counted by NP(a+b)*2^c for each pair (the argument of L996 (c)); writes rulesrun2.py
src = open('rulesrun.py').read()
old = """    return min(tX + tY + tZ, uX + uY + uZ + min(tX, tY, tZ), tX + uY + uZ, tY + uX + uZ, tZ + uX + uY)"""
new = """    best = min(tX + tY + tZ, uX + uY + uZ + min(tX, tY, tZ), tX + uY + uZ, tY + uX + uZ, tZ + uX + uY)
    if DPLUS:
        dd = min(tX, tY, tZ, NP[x + y] * 2 ** z, NP[x + z] * 2 ** y, NP[y + z] * 2 ** x)
        best = min(best, uX + uY + uZ + dd)
    return best"""
assert src.count(old) == 1
src = src.replace(old, new)
old2 = "MMAX = int(sys.argv[1]); MODE = sys.argv[2]; VERB = len(sys.argv) > 3"
new2 = "MMAX = int(sys.argv[1]); MODE = sys.argv[2]; VERB = len(sys.argv) > 3 and sys.argv[3] == 'v'\nDPLUS = MODE.endswith('+D')\nif DPLUS: MODE = MODE[:-2]"
assert src.count(old2) == 1
src = src.replace(old2, new2)
old3 = 'print(f"MODE {MODE} MMAX'
new3 = 'print(f"MODE {MODE}{\'+D\' if DPLUS else \'\'} MMAX'
assert src.count(old3) == 1
src = src.replace(old3, new3)
open('rulesrun2.py', 'w').write(src)
print("written rulesrun2.py")
