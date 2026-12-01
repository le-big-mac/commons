import io
p = 'rtest.py'
s = open(p, encoding='utf-8').read()
a = """    if not covered and r['N7'] <= 2796:
        top("largest N' in the case 'every other' of Statement 10 (text: 6000)", r['Nprime'], info)"""
b = """    r['other'] = (not covered and r['N7'] <= 2796)
    if not covered and r['N7'] <= 2796:
        top("largest N' in the case 'every other' of Statement 10 with N5 > 0", r['Nprime'] if r['N5'] > 0 else -1, info)
        top("largest N' in the case 'every other' of Statement 10 (text: 6000)", r['Nprime'], info)"""
assert s.count(a) == 1
s = s.replace(a, b)
a2 = """    'outside': lambda r: r['Nprime'] if r['N5'] <= 2772 else r['Nprime'] - 3000,
}"""
b2 = """    'outside': lambda r: r['Nprime'] if r['N5'] <= 2772 else r['Nprime'] - 3000,
    'other': lambda r: (r['Nprime'] + min(r['N5'], r['N7']) if r.get('other') else -1),
    'other5': lambda r: (r['Nprime'] + (2000 if r['N5'] > 0 else 0) if r.get('other') else -1),
}"""
assert s.count(a2) == 1
s = s.replace(a2, b2)
open(p, 'w', encoding='utf-8').write(s)
print('edited')
