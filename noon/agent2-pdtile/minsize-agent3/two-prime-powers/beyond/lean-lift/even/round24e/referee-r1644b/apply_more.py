src = open('e7_ref.py').read()
marker = "print('SUMMARY')"
assert src.count(marker) == 1
add = open('e7_more.txt').read()
f6f7, f8 = add.split("if fam_sel in ('more', 'F8'):")
new = f6f7 + open('e7_f9.txt').read() + "if fam_sel in ('more', 'F8'):" + f8
open('e7b_ref.py', 'w').write(src.replace(marker, new + marker))
print('e7b_ref.py written')
