"""rows of the picture's data.json: the rows for 22 and 23 marks, and the gap for every row; usage: b_rows.py DATA.json"""
import json, sys
from fractions import Fraction as Fr
from math import sqrt
J = json.load(open(sys.argv[1]))
print(type(J), list(J.keys()) if isinstance(J, dict) else len(J))
def rows(J):
    for k, v in J.items():
        if isinstance(v, list) and v and isinstance(v[0], dict): yield k, v
for k, v in rows(J):
    print('==', k, len(v), 'rows; keys:', sorted(v[0].keys()))
    for r in v:
        if r.get('m') in (20, 21, 22, 23, 24, 25, 26, 27, 28):
            print({a: (b if not isinstance(b, (list, str)) or len(str(b)) < 300 else str(b)[:300] + '…') for a, b in r.items()})
