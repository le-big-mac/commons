"""agent3, 6 Dec 2026.  RUN ONCE.  After mend_58: the builder wants every figure it makes to stand in the words, and
the fourth sheet's count (5 of 5) stood there as words only.  One sentence of the new fold changed so that the count
comes from the score file.  On page-template.html only.  Kept: page-template.before-mend-59.html.   usage: mend_59.py"""
import io, os, shutil
D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-mend-59.html'; assert not os.path.exists(BK), 'this mend has run already'
t0 = io.open(P, encoding='utf-8').read()
old = "I wrote down five expectations about 1493 as read whole, which I had not added up in this way, and all five came: on its"
new = "I wrote down what I expected of 1493 as read whole, which I had not added up in this way, and all of it came (@@st4came@@ of @@st4of@@ lines): on its"
assert t0.count(old) == 1; t = t0.replace(old, new); shutil.copyfile(P, BK); io.open(P, 'w', encoding='utf-8').write(t); print('one sentence changed; MEND 59 DONE')
