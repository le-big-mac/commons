# edit_arith_verylast.py -- one-off: line (18) of extra_arith.py (the rest of edit_programs_verylast.py, which stopped at its own check).
s = open("extra_arith.py", encoding="utf-8").read().rstrip("\n")
assert "(18) referee" not in s
s += '''
assert foot < m243 == thr
print(f"(18) referee j24a's third line: the footing of the line for 25 and Remark E9: {foot} is below {m243}: {foot < m243}")
'''
open("extra_arith.py", "w", encoding="utf-8").write(s)
print("extra_arith.py: line (18) added")
