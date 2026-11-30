"""The referee's two multisets on Z_255255 counted by the brief's apart/check_mixed.py (count_bad: slices, pure
Python, exact), which shares nothing with refcount.py.  usage: cross2.py 0|1"""
import sys, time
sys.path.insert(0, '/home/agent3/lean/lift-check/even/apart')
import check_mixed
from refcount import analyse
cases = [('(13,3,1)', [156520, 88011, 24585, 238735, 248460, 112710, 65065, 159450, 53592, 133595, 43428, 91845, 249249, 192045, 189615, 223650, 111825]),
         ('(11,5,1)', [156520, 88011, 24585, 153650, 248460, 112710, 65065, 159450, 53592, 218680, 43428, 91845, 249249, 106960, 189615, 223650, 26740])]
name, B = cases[int(sys.argv[1])]
t0 = time.time(); a = analyse(B, 255255)[0]['total']; b = check_mixed.count_bad(B, 255255)
print(name, B, 'on Z_255255: mine', a, 'check_mixed.count_bad', b, 'EQUAL' if a == b else 'DIFFERENT', 'seconds %.0f' % (time.time() - t0))
