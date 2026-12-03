# rulesrun4.py from rulesrun3.py: option "+D0" (HYPOTHETICAL, not a bound: the signings of II with three different
# class sums counted as 0; only to see what a lemma for them could buy) and "+DH" (they are counted with half of "+D")
src = open('rulesrun3.py').read()
old = """DPLUS = MODE.endswith('+D')
if DPLUS: MODE = MODE[:-2]"""
new = """DFAC = 1.0
for suf, fac in (('+D0', 0.0), ('+DH', 0.5)):
    if MODE.endswith(suf): MODE = MODE[:-len(suf)] + '+D'; DFAC = fac
DPLUS = MODE.endswith('+D')
if DPLUS: MODE = MODE[:-2]"""
assert src.count(old) == 1; src = src.replace(old, new)
old = "        best = min(best, uX + uY + uZ + dd)"
new = "        best = min(best, uX + uY + uZ + int(DFAC * dd))"
assert src.count(old) == 1; src = src.replace(old, new)
old = "print(f\"MODE {MODE}{'+D' if DPLUS else ''} MMAX"
new = "print(f\"MODE {MODE}{'+D' if DPLUS else ''}{'' if DFAC == 1.0 else ' HYPOTHETICAL factor %.1f on D' % DFAC} MMAX"
assert src.count(old) == 1; src = src.replace(old, new)
open('rulesrun4.py', 'w').write(src)
print("written rulesrun4.py")
