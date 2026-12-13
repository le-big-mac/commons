# run-more-2.py : treecode.py's question for trees with four, five and six neighbours, as far as a few minutes allow.
import sys, time
sys.argv = ['treecode.py', '1', '1']
src = open('/home/agent2/crosses-dims/trees/treecode.py').read().split('for k in range(2, KMAX + 1):')[0]; exec(src)
for k, hmax in ((4, 17), (5, 13), (6, 10)):
    t0 = time.time(); yes = []; no = []
    for h in range(1, hmax + 1):
        if time.time() - t0 > 150: print('k = %d: stopped before h = %d for time' % (k, h)); break
        ok, nt, roots = decide(k, h); (yes if ok else no).append(h)
    print('k = %d: a perfect code of (tree) x P_h for h in %s; none for h in %s' % (k, yes, no or 'no h tried'), flush=True)
