s = open('hc.py').read()
old = "print('(7,5):', s75)"
assert s.count(old) == 1
s = s.replace(old, "print('(7,5) (as returned):', s75)")
old = "print('all assertions hold')"
assert s.count(old) == 1
s = s.replace(old, '''# ---- after the second looks
assert 7440 + 48 + 3456 == 10944 and 6 * 10944 == 65664 and 6 * (10896 + 8 * 12) == 65952 > 65928       # the pair (r1); the referee's 65952
assert 11872 - 11839 == 33 and 11872 + 192 == 12064 > 12015 and TARGET - E - 17456 - 30928 == 6 * 11839    # Remark J, the two sentences more
print('after the second looks: (r1) 10944 = 7440 + 48 + 3456, 6 * 10944 = 65664; 6 * (10896 + 8 * 12) = 65952; 11872 - 11839 = 33; 11872 + 192 = 12064')
print('all assertions hold')''')
open('hc.py', 'w').write(s)
