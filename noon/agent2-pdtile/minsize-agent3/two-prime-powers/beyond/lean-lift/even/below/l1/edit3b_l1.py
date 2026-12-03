# edit3b_l1.py : the assertion of edit3_l1.py counted "6.59" wrongly (it occurs twice, not three times); nothing had been written.
s = open("edit3_l1.py").read()
assert s.count('src.count("6.59") >= 3') == 1
open("edit3_l1.py", "w").write(s.replace('src.count("6.59") >= 3', 'src.count("6.59") >= 2'))
