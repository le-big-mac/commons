s = open('rows1622.py').read()
old = "    else: o['X'] = 0\n"
new = "    else: o['X'] = 0\n    if o['splitC'] != (6, 6, 4): o['sC_other'] = o['sC']; o['sC'] = 0      # s_C is defined for the 3-split (6,6,4) of C only\n"
assert s.count(old) == 1; s = s.replace(old, new)
old2 = " (3) W <= 4 XW; XW <= 2208 + sC, sC <= 18, and sC = 0 unless C has 3-split (6,6,4)             [Lemma W]"
new2 = " (3) W <= 4 XW; XW <= 2208 + sC, sC <= 18, where sC is counted for the 3-split (6,6,4) of C only and is 0 otherwise  [Lemma W]"
assert s.count(old2) == 1; s = s.replace(old2, new2)
open('rows1622.py', 'w').write(s)
