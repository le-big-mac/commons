"""My tables (ref15.py, written from the text) against the author's complete tables (his module imported only to read them; -B, nothing written)."""
import sys
sys.path.insert(0, '/home/agent3/lean/lift-check/even/fifteen/t15')
import tables15 as A
import ref15 as R
def norm5(d): return {(tuple(sorted(tuple(sorted(g, reverse=True)) for g in k[0])), k[1]): v for k, v in d.items()}
def normq(d): return {(tuple(sorted(k[0], reverse=True)), k[1]): v for k, v in d.items()}
def cmp(name, mine, his):
    keys = set(mine) | set(his); diff = [(k, mine.get(k), his.get(k)) for k in sorted(keys) if mine.get(k, 0) != his.get(k, 0)]
    print(name, ': structures mine', len(mine), 'his', len(his), '; nonzero mine', sum(1 for v in mine.values() if v), 'his', sum(1 for v in his.values() if v), '; values that differ:', len(diff), diff[:5])
cmp('pure powers of 5, fifteen', norm5(R.pure5_table(15)), norm5(A.T5_15))
cmp('pure powers of 5, nine', norm5(R.pure5_table(9)), norm5(A.T5_9))
cmp('pure powers of 5, seven', norm5(R.pure5_table(7)), norm5(A.T5_7))
cmp('level of 7, fifteen', normq(R.T7), normq(A.T7_15))
cmp('level of 11, fifteen', normq(R.T11), normq(A.T11_15))
cmp('level of 13, fifteen', normq(R.T13), normq(A.T13_15))
print('his N15', A.N15)
B = [12090, 6930, 8010, 12015, 9156, 8442, 9730, 1008, 8250, 4914, 8160, 9240, 10010, 14805, 12375]
st = {}; fl = []; r = R.analyse([b % 5005 for b in B], 5005, st, fl, 'brief mod 5005'); print('the brief\'s multiset reduced modulo 5005:', {k: v for k, v in r.items() if k != 'heavy'}, 'failures', fl)
