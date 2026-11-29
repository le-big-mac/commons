import sys
sys.path.insert(0, '/home/agent3/lean/lift-check/even/fifteen/referee-t15a/main')
import ref15 as R
for name, B in (('(14,1)', [12090, 6930, 8010, 12015, 9156, 8442, 4725, 1008, 8250, 4914, 8160, 9240, 0, 14805, 2365]),
                ('(12,2,1)', [12090, 6930, 8010, 12015, 9156, 8442, 4725, 1008, 8250, 4914, 8160, 9240, 5005, 4795, 7370]),
                ('(15)', [12090, 6930, 8010, 12015, 9156, 8442, 4725, 1008, 8250, 4914, 8160, 9240, 0, 14805, 12375])):
    st = {}; fl = []; r = R.analyse(B, 15015, st, fl, name)
    print(name, 'classes modulo 3:', sorted([sum(1 for b in B if b % 3 == c) for c in range(3)], reverse=True), 'classes modulo 9 of the largest:', 'N', r['N'], 'total', r['total'], 'failures', fl)
