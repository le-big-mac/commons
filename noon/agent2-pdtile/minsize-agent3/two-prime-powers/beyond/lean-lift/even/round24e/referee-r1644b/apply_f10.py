src = open('e7_ref.py').read()
marker = "print('SUMMARY')"
assert src.count(marker) == 1
src = src.replace(marker, open('e7_f10.txt').read() + open('e7_f11.txt').read() + open('e7_f12.txt').read() + open('e7_f13.txt').read() + marker)
old = "    print(name, fam, 'n=%d' % n,"
assert src.count(old) == 1
new = """    if not r['heavy']:
        st['notheavy'] = st.get('notheavy', 0) + 1
        st['nh_maxNp'] = max(st.get('nh_maxNp', 0), r['Np']); st['nh_maxout'] = max(st.get('nh_maxout', 0), r['out']); st['nh_maxSp'] = max(st.get('nh_maxSp', 0), r['Sp'])
        if r['Np'] > 17440: fail('H24: N prime above 17440')
        if r['Sp'] > 13068: fail('S prime above 13068')
        if r['out'] > 492740: fail('Theorem (i): above 492740')
"""
src = src.replace(old, new + old)
open('e7c_ref.py', 'w').write(src)
print('e7c_ref.py written')
