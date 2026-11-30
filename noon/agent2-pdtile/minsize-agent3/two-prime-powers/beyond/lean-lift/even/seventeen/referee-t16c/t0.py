import sys, time
sys.path.insert(0, '/home/agent3/lean/lift-check/even/seventeen/referee-t16c')
import rflib as L
B = [183, 183, 184, 184, 237, 237, 332, 332, 406, 406, 620, 620, 700, 700, 908, 908]
t = time.time()
A = L.analyse(B, 945)
f = 2
out = ~A['F0']
print('total', f * int(A['ANY'].sum()), 'F0', f * int(A['F0'].sum()), "N'", f * int((A['N'] & out).sum()),
      'II', f * int((A['II'] & out).sum()), 'III', f * int((A['III'] & out).sum()), 'LOW not in N', f * int((A['LOW'] & ~A['N']).sum()),
      'split', A['j0'], A['sizes'], 'seconds %.2f' % (time.time() - t))
t = time.time()
for _ in range(20):
    A = L.analyse(B, 945)
print('per call %.3f s' % ((time.time() - t) / 20))
# small sanity checks against known values: beta(3)=1/4, beta(4)=3/8, beta(6)=11/32
print('three equal', L.count_total([0, 0, 0], 3) if False else None)
print([0,1,2], 'on Z_3:', 2 * int(L.analyse([0, 1, 2], 3)['ANY'].sum()), 'of 8')
print([0,0,1,1], 'on Z_3:', 2 * int(L.analyse([0, 0, 1, 1], 3)['ANY'].sum()), 'of 16')
