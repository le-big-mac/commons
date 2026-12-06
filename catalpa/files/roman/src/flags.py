# How many fields does the rule for a Roman field flag in each country?  Roads only; no church is read.   flags.py COUNTRY [COUNTRY ...]
import sys, os
sys.path.insert(0, os.path.expanduser('~/roman/sheet')); import score_roman as S
import numpy as np
for c in sys.argv[1:]:
    F = S.fields(c); G = S.groups(F); n = len(F); b = [k for k, v in F.items() if v['flag'] == 'both']; o = [k for k, v in F.items() if v['flag'] == 'one']
    strong = sum(1 for v in F.values() if v['R'] >= 0.4)
    print(f'{c}: {n} fields ({strong} with a cross of strength 0.4 or more); flagged by both arms {len(b)} (by chance {n * 0.0238 ** 2:.1f}); by one arm {len(o)}; grids {len(set(G.values()))}; grids of 2 fields or more {sum(1 for g in set(G.values()) if sum(1 for q in G if G[q] == g) >= 2)}')
    for k in sorted(b + o): print(f'      {k[0] / 10:.1f} {k[1] / 10:.1f} {F[k]["flag"]:4s} bearing {F[k]["tn"]:+5.1f} R {F[k]["R"]:.2f} km {F[k]["km"]:.0f}')
