# tallies the per-class lines of my runs (written by y20ref.py)
import ast, sys, collections
tot = 0; non = 0; excsets = 0; mxY = 0; mxZ = 0; mxExc = 0; mxTw = 0; h = 0; nh = 0; mxNnh = 0; mxNwithExc = 0; eq = 0
kinds = collections.Counter()
for fn in sys.argv[1:]:
    for line in open(fn):
        if ' | {' not in line: continue
        label, d = line.split(' | ', 1)
        o = ast.literal_eval(d.strip())
        tot += 1; kinds[fn] += 1
        mxY = max(mxY, o['Y']); mxZ = max(mxZ, o['Z'])
        tw = False
        for nm in ('A', "A'"):
            N_, E_, t_, l5, H_ = o[nm]
            mxExc = max(mxExc, E_); mxTw = max(mxTw, t_)
            if t_: tw = True
            if E_: excsets += 1; mxNwithExc = max(mxNwithExc, N_)
            if H_: h += 1
            else: nh += 1; mxNnh = max(mxNnh, N_)
            if o['Y'] == N_ + E_ and E_ > 0: eq += 1
        if tw: non += 1
print(dict(kinds))
print('classes of twenty:', tot, '; theta or theta-prime not one-to-one on', non, '; largest |Y|', mxY, '; largest |Z|', mxZ, '; largest |Exc| of an eighteen', mxExc, '; most values taken twice', mxTw)
print('eighteens (A and A-prime): full group in H18:', h, '; not:', nh, '; largest N-prime outside H18', mxNnh, '; eighteens with Exc not empty', excsets, '; largest N-prime beside Exc not empty', mxNwithExc, '; |Y| = N-prime + Exc with Exc not empty:', eq)
print('RESULT: tally printed')
