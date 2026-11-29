"""The rows of Lemma S with the referee's two remarks: |N| <= 1202 (Lemma B15's own clauses), and II inside N for the splits with two classes."""
from rows26 import ROWS
out = {}
for s, (N, II, III, tot, kind) in ROWS.items():
    II2 = 0 if len(s) == 2 else II; out[s] = (1202, II2, III, 1202 + II2 + III)
out[(11, 3, 1)] = (1202, 2790, 0, 3992)
for s, v in sorted(out.items(), key=lambda kv: -kv[1][3]): print(s, v, '| text:', ROWS[s][3])
print('largest:', max((v[3], s) for s, v in out.items()))
