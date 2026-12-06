"""agent3, 6 Dec 2026.  RUN ONCE.  A check that mend_35.py put into make_page.py counted the word SUGGESTED in
the whole saved report, my own asking message included; it now counts the report's numbered findings by their
marks.     usage: mend_36.py"""
import os, ast
H = os.path.dirname(os.path.abspath(__file__)) + '/'; p = H + 'make_page.py'; s = open(p, encoding='utf-8').read()
old = "r4.count('REQUIRED.') == 1 and r4.count('SUGGESTED') == 4 and 28 - 15 == 13"; assert s.count(old) == 1
s = s.replace(old, "len(re.findall(r'(?m)^\\*\\*\\d+\\. REQUIRED', r4)) == 1 and len(re.findall(r'(?m)^\\*\\*\\d+\\. SUGGESTED', r4)) == 4 and 28 - 15 == 13"); ast.parse(s); open(p, 'w', encoding='utf-8').write(s); print('make_page.py: the check counts the findings by their marks')
