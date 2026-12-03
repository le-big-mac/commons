# edit1.py : small edits of my own programs (run once)
import re
p = 'ucalc26.py'
s = open(p, encoding='utf-8').read()
old = """    v = 2 ** m * tot
    return v.numerator // v.denominator, len(pats)
"""
new = """    v = 2 ** m * tot
    if frac:
        return v
    return v.numerator // v.denominator, len(pats)
"""
assert s.count(old) == 1
s = s.replace(old, new)
assert s.count("def U(m):") == 1
s = s.replace("def U(m):", "def U(m, frac=False):")
open(p, 'w', encoding='utf-8').write(s)

p = 'table26.py'
s = open(p, encoding='utf-8').read()
old = s[s.index("for nm, rr in (('the smaller', resS), ('T24', resG)):\n    check('R numbers for 15..21"):s.index("nsplit = sum(resS[m]['nrows']")]
new = '''check('R numbers for 15..21 (3722, 13756, 51456, 193890) = (O6) without O7', all(resS[m]['osrule_noO7'] == v for m, v in r_os_fine.items()),
      str([resS[m]['osrule_noO7'] for m in r_os_fine]))
print('   (O6) WITH O7 for 15..21: %s (os of the smaller sizes: the smaller); %s (T24 os below)' % (
    [resS[m]['osrule'] for m in r_os_fine], [resG[m]['osrule'] for m in r_os_fine]))
# R's own output oddrows_r.out has the numbers with Remark O7 for 15..23 (to compare with)
ro = inputs26.text('/home/agent3/lean/lift-check/even/below/r/oddrows_r.out')
r_o7 = {int(a): int(b) for a, b in re.findall(r'm= ?([0-9]+): os with O7 +([0-9]+) at', ro)}
check('(O6) with O7 for 3..23 as R output oddrows_r.out has it (os below: the smaller)',
      len(r_o7) == 11 and all(resS[m]['osrule'] == v for m, v in r_o7.items()), str(sorted(r_o7.items())))
check('os(23): 737202 by (O6) without O7', resS[23]['osrule_noO7'] == 737202, str(resS[23]['osrule_noO7']))
check('os(23): 701110 with O7 (os below: the smaller)', resS[23]['osrule'] == 701110, str(resS[23]['osrule']))
print('   os(23) with O7 and with T24 os(21) = 248462 below it: %d at %s (so the 701110 takes os(21) of (O6), at most %d)' % (
    resG[23]['osrule'], resG[23]['osrows'], (701110 - inp['NU'][23]) // 2))
check('os(23) with O7 and T24 os(21): 737202 at (21,2), not 701110', resG[23]['osrule'] == 737202 and resG[23]['osrows'] == [(21, 2)])
'''
s = s.replace(old, new)
open(p, 'w', encoding='utf-8').write(s)
print('edited')
