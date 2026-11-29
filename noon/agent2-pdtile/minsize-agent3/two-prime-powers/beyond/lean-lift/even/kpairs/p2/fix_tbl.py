s = open('edit_after_referee.py', encoding='utf-8').read()
old = '''tbl = [x for x in R if x.startswith("| ") and ("Cells" in x or "constant" in x)] 
sep = [x for x in R if x.startswith("|---|---|---|---|")]
assert len(tbl) == 6 and len(sep) == 1, (len(tbl), len(sep))
TABLE = "\\n".join([tbl[0], sep[0]] + tbl[1:])'''
new = '''i0 = [i for i, x in enumerate(R) if x.startswith("| Cells | Kind |")]
assert len(i0) == 1 and R[i0[0] + 1].startswith("|---|---|---|---|")
tbl = R[i0[0]:i0[0] + 7]
assert all(x.startswith("|") for x in tbl) and not R[i0[0] + 7].startswith("|"), tbl
TABLE = "\\n".join(tbl)'''
assert s.count(old) == 1
open('edit_after_referee.py', 'w', encoding='utf-8').write(s.replace(old, new)); print("fixed")
