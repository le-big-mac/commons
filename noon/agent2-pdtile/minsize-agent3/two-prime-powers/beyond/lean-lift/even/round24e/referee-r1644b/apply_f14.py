src = open('e7_ref.py').read()
marker = "print('SUMMARY')"
assert src.count(marker) == 1
open('e7e_ref.py', 'w').write(src.replace(marker, open('e7_f14.txt').read() + marker))
print('e7e_ref.py written')
