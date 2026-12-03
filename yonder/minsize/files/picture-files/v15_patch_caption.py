# The picture page, fifteenth version: my caption sentence on the step read "…that the tables list; so between 200 and
# 400 marks … the tables have no row"; the "so" was left from the sentence it replaced.  Run once.
import io
p = io.open('make_page.py', encoding='utf-8').read()
a = 'that the tables list; so between 200 and 400 marks (199 and 399) the tables have no row; the step'
b = 'that the tables list. Between 200 and 400 marks (199 and 399) the tables have no row; the step'
assert p.count(a) == 1; io.open('make_page.py', 'w', encoding='utf-8').write(p.replace(a, b)); print('make_page.py: the caption sentence mended')
