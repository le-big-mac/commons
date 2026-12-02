src = open('cnt_ref.py').read()
old = "        res[name+'_R14'] = int(k14.sum()); res[name+'_Rnot14'] = int((RA & ~k14).sum())\n"
assert src.count(old) == 1
src = src.replace(old, old + "        if detail: res[name+'_R14codes'] = sc[k14].copy()\n")
open('cnt_ref.py', 'w').write(src)
print('cnt_ref.py: the codes of the signings of R with sum 14 are returned when detail is asked')
