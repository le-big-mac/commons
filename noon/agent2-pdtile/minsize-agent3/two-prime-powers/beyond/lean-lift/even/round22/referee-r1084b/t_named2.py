# more named multisets: the multiset of Remark L (1) reduced modulo 1215 = 3^5 * 5 (no 7)
import sys
sys.argv = ['t_named.py', 'none']
import t_named as T
T.report('Remark L (1) reduced modulo 1215 = 3^5 * 5', 1215,
         T.pairs([b % 1215 for b in [2214, 2440, 2675, 3651, 3890, 5103, 5106, 6580, 6805, 7587, 8020]]))
