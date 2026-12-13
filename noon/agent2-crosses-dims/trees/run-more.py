# run-more.py : treecode.py's question for more layers: k = 3 up to h = 22, k = 4 and 5 up to h = 12; and which types are left for k = 3.
import sys, time
sys.argv = ['treecode.py', '1', '1']
src = open('/home/agent2/crosses-dims/trees/treecode.py').read().split('for k in range(2, KMAX + 1):')[0]; exec(src)
for k, hmax in ((3, 22), (4, 12), (5, 11)):
    t0 = time.time(); yes = []; no = []
    for h in range(1, hmax + 1):
        ok, nt, roots = decide(k, h); (yes if ok else no).append(h)
    print('k = %d, h = 1..%d: a perfect code of (tree) x P_h for h in %s; none for h in %s (the largest h has %d types)' % (k, hmax, yes, no or 'no h', nt), flush=True)
