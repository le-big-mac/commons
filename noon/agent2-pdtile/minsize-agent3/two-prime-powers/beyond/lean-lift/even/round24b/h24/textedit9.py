s = open('part3.md').read()
a = "The numbers below are copied by program from the output files."
b = "The outputs below are copied by program from the output files (`assemble.py`; a line longer than 900 characters in the table, 420 in the runs, is cut at \" …\": the files have every line whole), and the summary after the runs is computed from them (`summary.py`)."
assert s.count(a) == 1; s = s.replace(a, b)
open('part3.md', 'w').write(s)
print('text edits 9 made')
