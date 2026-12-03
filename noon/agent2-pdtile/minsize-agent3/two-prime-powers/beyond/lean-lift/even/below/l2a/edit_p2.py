# edit_p2.py -- one edit of p2_families.py: also print, by kind, the largest exact row with its family.
s = open('p2_families.py', encoding='utf-8').read()
a = """            if val > top.get(kk, (-1,))[0]:
                top[kk] = (val, key, e)
"""
b = """            if val > top.get(kk, (-1,))[0]:
                top[kk] = (val, key, e)
            if e > topex.get(kk, (-1,))[0]:
                topex[kk] = (e, key)
"""
assert s.count(a) == 1
s = s.replace(a, b)
a = """    top = {}
    cnt = {}
"""
b = """    top = {}
    topex = {}
    cnt = {}
"""
assert s.count(a) == 1
s = s.replace(a, b)
a = """        print('    %-8s %5d families  largest F = %.6f at the family %s (the exact row there: %.6f)' % (
            kk, cnt[kk.split()[0]], float(val), key, float(e)))
"""
b = """        print('    %-8s %5d families  largest F = %.6f at the family %s (the exact row there: %.6f); largest exact row %.6f at %s' % (
            kk, cnt[kk.split()[0]], float(val), key, float(e), float(topex[kk][0]), topex[kk][1]))
"""
assert s.count(a) == 1
s = s.replace(a, b)
open('p2_families.py', 'w', encoding='utf-8').write(s)
print('edited')
